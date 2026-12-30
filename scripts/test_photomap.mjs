import test from 'node:test';
import assert from 'node:assert/strict';
import worker, {association} from '../deploy/photomap/worker.mjs';
const id = 'ABCDEF0123.com.robin.gpsimage';
const env = {PINSHOT_MAP_DOMAIN:'go.pinshot.dev',PINSHOT_MAP_OPEN_DOMAIN:'open.pinshot.dev',PINSHOT_MAP_APP_ID:id,PINSHOT_MAP_LIVE:'1'};
const direct='https://apps.apple.com/app/id6784540498';
const page='https://robincoderzhao.github.io/pinshot-legal/';
const send=(path, config=env, ua='iPhone Safari', lang='en', host=env.PINSHOT_MAP_DOMAIN,method='GET')=>
  worker.fetch(new Request('https://'+host+path,{method,headers:{'user-agent':ua,'accept-language':lang}}),config);
const location=r=>r.headers.get('Location');
test('association served directly as JSON for both explicit hosts', async()=>{
  const expected=association(env);
  assert.deepEqual(expected.applinks.details[0].appIDs,[id]);
  assert.equal(expected.applinks.details[0].components.length,8);
  for (const name of [env.PINSHOT_MAP_DOMAIN,env.PINSHOT_MAP_OPEN_DOMAIN]){
    const res=await send('/.well-known/apple-app-site-association',env,'Apple','en',name);
    assert.equal(res.status,200);
    assert.equal(res.headers.get('Content-Type'),'application/json');
    assert.deepEqual(await res.json(),expected);
    assert.equal(location(res),null);
  }
  assert.equal((await send('/.well-known/apple-app-site-association',env,'bot','en','bad.example')).status,404);
});
test('staged, unconfigured and malformed settings never advertise a fake host',async()=>{
  for (let missing of [{},{...env,PINSHOT_MAP_DOMAIN:'go.example.com'},{...env,PINSHOT_MAP_APP_ID:'not-a-team'}]){
    assert.equal(association(missing),null);
    assert.equal((await send('/.well-known/apple-app-site-association',missing)).status,404);
    assert.equal(location(await send('/m/1/y/road',missing)),direct);
  }
  assert.equal(location(await send('/m/1/t/paper',{...env,PINSHOT_MAP_LIVE:'0'})),direct);
});
test('each known Apple link opens the configured App Store fallback, no arbitrary redirect',async()=>{
  for (const {"/":p} of association(env).applinks.details[0].components){
    for(const ua of ['iPhone','Macintosh','iPad']) {
      let res=await send(p,env,ua);
      assert.equal(res.status,302);assert.equal(location(res),direct);
    }
    for(const ua of ['iPhone MicroMessenger','Android','Windows NT','iPad Instagram','WhatsApp','unknown']){
      const [, , ,scope,style]=p.split('/');
      const res=await send(p,env,ua,'zh-CN');
      assert.equal(location(res),page+'zh/photomap/?scope='+scope+'&style='+style);
    }
    assert.equal(location(await send(p,env,'iPhone MicroMessenger','en',env.PINSHOT_MAP_OPEN_DOMAIN)),direct);
  }
});
test('invalid versions, extra payloads and nested URLs are never forwarded',async()=>{
  for(const p of ['/m/1/t/road?next=https://example.com','/m/1/t/null','/m/3/t/paper','/m/1/t/%2froad','/m/1/t/road/']){
    assert.equal(location(await send(p)),page+'photomap/');
  }
  assert.equal((await send('/m/1/t/road',env,'iPhone','en',env.PINSHOT_MAP_DOMAIN,'POST')).status,405);
  assert.equal((await send('/apple-app-site-association',env,'bot','en',env.PINSHOT_MAP_DOMAIN,'HEAD')).status,200);
  assert.equal(location(await send('/m/1/t/road',{...env,PINSHOT_MAP_CAMPAIGN:'photomap'})),
    'https://apps.apple.com/app/apple-store/id6784540498?pt=129079916&ct=photomap&mt=8');
});
test('all supported language fallbacks keep only template and period',async()=>{
  for(const [lang,prefix] of [['zh-Hant','zh-hant/'],['zh-TW','zh-hant/'],['zh-Hans','zh/'],['ja','ja/'],['es','es/'],['fr','fr/'],['de','']]){
    assert.equal(location(await send('/m/1/y/night',env,'Android',lang)),page+prefix+'photomap/?scope=y&style=night');
  }
});
test('custom product page is optional and cannot change the target host',async()=>{
  const uuid='544e7fe1-cf0c-4c68-bba0-0e22a7ec452c';
  const route='/m/1/y/road';
  for(const value of ['invalid','https://example.com', 'a&to=other']) {
    assert.equal(location(await send(route,{...env,PINSHOT_MAP_PPID:value})),direct);
  }
  assert.equal(location(await send(route,{...env,PINSHOT_MAP_PPID:uuid})),direct+'?ppid='+uuid);
  const active=await send(route,{...env,PINSHOT_MAP_PPID:uuid,PINSHOT_MAP_CAMPAIGN:'photomap'});
  assert.equal(location(active),'https://apps.apple.com/app/apple-store/id6784540498?pt=129079916&ct=photomap&mt=8&ppid='+uuid);
});
test('links accept HTTPS on the configured hosts only and HEAD never returns a body',async()=>{
  for(const prefix of ['http://go.pinshot.dev','https://go.pinshot.dev:8443']){
    const response=await worker.fetch(new Request(prefix+'/m/1/y/night'),env);
    assert.equal(response.status,400);
    assert.equal(location(response),null);
  }
  assert.equal(association({...env,PINSHOT_MAP_OPEN_DOMAIN:env.PINSHOT_MAP_DOMAIN}),null);
  const res=await send('/m/1/t/night',env,'iPhone','en',env.PINSHOT_MAP_DOMAIN,'HEAD');
  assert.equal(res.status,302);
  assert.equal(await res.text(),'');
  assert.equal(res.headers.get('referrer-policy'),'no-referrer');
  assert.equal(res.headers.get('cache-control'),'no-store');
});
