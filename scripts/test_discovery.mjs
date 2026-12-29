import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import {inspectGPS} from '../assets/gps-reader.js';

const base = 'https://robincoderzhao.github.io/pinshot-legal/';
const templ = p=>fs.readFileSync(new URL('../assets/'+p,import.meta.url),'utf8');
function campaign(query) {
  const refs=['../gps-check/', '../zh/guide/#files', '#details','../privacy/', '../samples/lake-A.mp4',
              'https://example.com/', 'https://apps.apple.com/app/apple-store/id6784540498?pt=129079916&ct=website&mt=8',
              'https://apps.apple.com/app/apple-store/id123?pt=129079916&ct=untouched','https://robincoderzhao.github.io/other/',
              '../missing-location/', '../mac-camera-gps/', '../#pro', '#check-original'];
  const location=new URL(base+'guide/'+query);
  const nodes=refs.map((href,i)=>({
    tagName:i===1?'OPTION':'A',getAttribute:()=>href,hasAttribute:()=>false,
    [i===1?'value':'href']:href
  }));
  const document={currentScript:{src:base+'assets/lesson-source.js?v=1'},querySelectorAll:()=>nodes};
  vm.runInNewContext(templ('lesson-source.js'),{document,location,URL});
  const after=nodes.map(x=>x.href||x.value);
  for(const i of [2,3,4,5,7,8,12])assert.equal(after[i],refs[i]);
  return after.map(x=>new URL(x,location));
}
test('Only explicit, approved campaign labels survive page and locale changes',()=>{
  for(const [src,tag] of [['utm_source=chatgpt.com','chatgptweb'],['from=youtube','pinshot-youtube-202611'],['from=bilibili','pinshot-bili-202611']]){
    const paths=campaign('?'+src+'&q=private&filename=personal.jpg');
    assert.equal(paths[0].href,base+'gps-check/?'+src);
    assert.equal(paths[9].href,base+'missing-location/?'+src);
    assert.equal(paths[10].href,base+'mac-camera-gps/?'+src);
    assert.equal(paths[11].href,base+'?'+src+'#pro');
    assert.equal(paths[1].href,base+'zh/guide/?'+src+'#files');
    assert.deepEqual(Object.fromEntries(paths[6].searchParams),{pt:'129079916',ct:tag,mt:'8'});
  }
  assert.equal(campaign('?from=youtube&utm_source=chatgpt.com')[6].searchParams.get('ct'),'pinshot-youtube-202611');
});
test('Do not infer a channel, accept conflicting tags or forward tokens',()=>{
  for(const query of ['','?from=chatgpt','?utm_source=chatgpt.com.example','?utm_source=chatgpt.com&utm_source=other','?from=youtube&from=bilibili','?q=private']){
    const paths=campaign(query);
    assert.equal(paths[6].searchParams.get('ct'),'website');
    assert.equal(paths[1].search,'');
  }
});
test('The public MP4s reproduce both detector outcomes',async()=>{
  for(const [letter,result] of [['A','present'],['B','absent']]){
    const url=new URL('../samples/lake-'+letter+'.mp4',import.meta.url);
    assert.deepEqual(await inspectGPS(new Blob([fs.readFileSync(url)])),{kind:'video',result});
  }
});
test('Allowance preview covers 0 remaining, exact capacity, invalid inputs and Mac folders',()=>{
  const amount={valueAsNumber:6,validity:{valid:true}},free={valueAsNumber:20,validity:{valid:true}};
  const folder={checked:false},result={},progress={},demo={};
  const links={'[data-next]':{},'[data-enough]':{},'[data-limited]':{},'[data-folder]':{}};
  const panel={dataset:{allowance:JSON.stringify({enough:'left {remain}',limited:'available {free}, wait {remain}',empty:'new month',folder:'pro',invalid:'invalid'})},
    parentElement:{querySelector:()=>demo},addEventListener(){},
    querySelector(key){return {...links,'[data-selected]':amount,'[data-left]':free,'[value="folder"]':folder,progress,output:result}[key]}};
  const ctx={document:{querySelector:()=>panel},window:{addEventListener(){}}};
  vm.runInNewContext(templ('allowance.js'),ctx);
  assert.equal(result.textContent,'left 14');
  const visible=()=>Object.keys(links).filter(k=>k!=='[data-next]'&&!links[k].hidden);
  for(const [balance,expected] of [[4,'available 4, wait 2'],[6,'left 0'],[0,'new month']]){
    free.valueAsNumber=balance;ctx.refreshAllowance();assert.equal(result.textContent,expected);
    assert.deepEqual(visible(), [balance===6?'[data-enough]':'[data-limited]']);
  }
  folder.checked=true;ctx.refreshAllowance();assert.equal(result.textContent,'pro');
  assert.deepEqual(visible(),['[data-folder]']);
  assert.ok(progress.hidden);
  free.validity.valid=false;ctx.refreshAllowance();assert.equal(result.textContent,'invalid');
  assert.ok(links['[data-next]'].hidden);
  assert.deepEqual(visible(),[]);
});

function checker() {
  const element=()=>({append(){},replaceChildren(){},removeAttribute(){},setAttribute(){},
    addEventListener(){},classList:{remove(){}},focus(){document.activeElement=this}});
  const controls={};
  const panel={dataset:{gpsCheck:JSON.stringify({summary:'{found}/{total}'})},
    querySelector:key=>controls[key]??=element()};
  const document={createElement:element,querySelector:()=>panel,addEventListener(){}};
  const ctx={document,window:{addEventListener(){}},inspectGPS,AbortController};
  vm.runInNewContext(templ('gps-check.js').replace(/^import .*?;\n/,''),ctx);
  return {ctx,controls,document};
}

test('GPS advice distinguishes missing tags from unreadable files and resets between batches',()=>{
  const {ctx,controls}=checker();
  const decisions=['found','unknown','missing','install'];
  for(const [results,expected] of [
    [['absent'],['missing','install']],
    [['present'],['found']],
    [['unknown'],['unknown']],
    [['present','unknown'],['found','unknown']],
    [['absent','unknown'],['unknown','missing','install']],
    [['present','absent'],['found','missing','install']],
    [['present','absent','unknown'],['found','unknown','missing','install']]
  ]){
    ctx.show(results.map(result=>({kind:'jpeg',result})));
    assert.deepEqual(decisions.filter(key=>!controls['[data-'+key+']'].hidden),expected);
    assert.equal(controls['.gps-result-links'].hidden,false);
    ctx.reset();
    assert.equal(controls['.gps-result-links'].hidden,true);
  }
});

test('Two real MP4 samples offer export checks first without stealing keyboard focus',async()=>{
  const {ctx,controls,document}=checker();
  const samples=['A','B'].map(letter=>new Blob([fs.readFileSync(new URL('../samples/lake-'+letter+'.mp4',import.meta.url))]));
  const scan=ctx.scan(samples);
  assert.equal(document.activeElement,controls['[role=status]']);
  controls['[data-clear]'].focus();
  await scan;
  assert.equal(document.activeElement,controls['[data-clear]']);
  assert.equal(controls['[role=status]'].textContent,'1/2');
  assert.equal(controls['[data-found]'].hidden,false);
  assert.equal(controls['[data-missing]'].hidden,false);
  assert.equal(controls['[data-unknown]'].hidden,true);
  ctx.reset(true);
  assert.equal(document.activeElement,controls['input[type=file]']);
});

test('Every localized result heading is focusable before guidance and reset',()=>{
  for(const locale of ['', 'zh/', 'zh-hant/', 'fr/', 'es/', 'ja/']){
    const page=fs.readFileSync(new URL('../'+locale+'gps-check/index.html',import.meta.url),'utf8');
    assert.match(page,/<h2[^>]+role="status"[^>]+tabindex="-1"/);
    const controls=page.match(/data-(?:found|unknown|missing|install|clear)\b/g);
    assert.deepEqual(controls,['data-found','data-unknown','data-missing','data-install','data-clear']);
  }
});
