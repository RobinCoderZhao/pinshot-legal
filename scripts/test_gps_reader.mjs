// Minimal metadata fixtures. No photos or videos from a personal library.
import test from 'node:test';
import assert from 'node:assert/strict';
import {inspectGPS} from '../assets/gps-reader.js';

const join = (...chunks) => Buffer.concat(chunks.map(x => typeof x === 'string' ? Buffer.from(x, 'latin1') : x));
const n16 = n => { const v = Buffer.alloc(2); v.writeUInt16BE(n); return v; };
const n32 = n => { const v = Buffer.alloc(4); v.writeUInt32BE(n); return v; };
function box(kind,...payload) {
  const body = join(kind,...payload);
  return join(n32(body.length + 4), body);
}
function tiff({little=false, location=true, west='W', longitude=12, denominator=1}={}) {
  const bytes = Buffer.alloc(128);
  let at=0;
  const put=(n,width=2)=>{
    if(little) bytes.writeUIntLE(n,at,width);
    else bytes.writeUIntBE(n,at,width);
    at+=width;
  };
  put(little ? 0x4949 : 0x4d4d);
  put(42); put(8,4); put(location ? 1:0);
  if(!location) return bytes;
  put(0x8825);put(4);put(1,4);put(26,4);put(0,4);
  put(4);
  for (const [tag,value] of [[1,'N'],[2,80],[3,west],[4,104]]) {
    put(tag);put(tag%2 ? 2:5);put(tag%2 ? 2:3,4);
    if(tag%2){bytes[at]=value.charCodeAt(0);at+=4;}
    else put(value,4);
  }
  put(0,4);
  for(const n of [46,42,0,longitude,3,0]){put(n,4);put(denominator,4);}
  return bytes;
}
function jpeg(opts) {
  const exif = join('Exif\0\0',tiff(opts));
  return join(n16(0xffd8),n16(0xffe1),n16(exif.length+2),exif,
    n16(0xffc0),n16(11),Buffer.from([8,0,8,0,8,1,1,17,0]),
    n16(0xffda),n16(8),Buffer.from([1,1,0,0,63,0]),n16(0xffd9));
}
function heic(located,method=0) {
  const exif=join(n32(6),'Exif\0\0',tiff({location:located}));
  const type=box('ftyp','heic',n32(0),'mif1');
  const info=box('iinf',n32(0),n16(1),box('infe',n32(2<<24),n16(3),n16(0),'Exif','\0'));
  const meta=offset=>box('meta',n32(0),info,
    box('iloc',n32(1<<24),n16(0x4400),n16(1),n16(3),n16(method),n16(0),n16(1),n32(offset),n32(exif.length)));
  return join(type,meta(type.length+meta(0).length+8),box('mdat',exif));
}
const coords='+46.6945+012.0854/';
function movie(part,kind='vide') {
  return join(box('ftyp','isom',n32(0)),box('moov',box('trak',
    box('mdia',box('hdlr',n32(0),n32(0),kind))),part),box('mdat',coords));
}
const xyz=value=>box('udta',box('©xyz',n16(value.length),n16(0),value));
const metadata=box('meta',n32(0),box('keys',n32(0),n32(1),
  box('mdta','com.apple.quicktime.location.ISO6709')),
  box('ilst',box(n32(1),box('data',n32(1),n32(0),coords))));
const loci=box('udta',box('loci',n32(0),n16(0),n16(0),n32(12*65536),n32(46*65536),n32(0),'earth\0\0'));
for (const [desc,file,expected] of [
 ['JPEG Motorola',jpeg(),'present'], ['JPEG Intel',jpeg({little:true}),'present'],
 ['JPEG without coordinates',jpeg({location:false}),'absent'],
 ['EXIF incomplete pair',jpeg({west:'?'}),'unknown'],
 ['EXIF invalid degrees',jpeg({longitude:185}),'unknown'],
 ['EXIF invalid fraction',jpeg({denominator:0}),'unknown'],
 ['HEIC with GPS',heic(true),'present'], ['HEIC without GPS',heic(false),'absent'],
 ['HEIC unsupported reference',heic(true,1),'unknown'],
 ['QuickTime ©xyz',movie(xyz(coords)),'present'],['QuickTime keys',movie(metadata),'present'],
 ['3GPP location box',movie(loci),'present'],['Invalid ISO 6709 value',movie(xyz('+98.0000+036.500/')),'unknown'],
 ['Ignore coordinates in payload',movie(box('free',coords)),'absent'],
 ['Do not classify audio as video',movie(xyz(coords),'soun'),'unknown'],
 ['Truncated segment',jpeg().subarray(0,44),'unknown'],['Truncated video',movie(metadata).subarray(0,25),'unknown'],
 ['Unknown format',Buffer.from('filename.jpg +23.00+123.00/'),'unknown'],
 ['Empty file',Buffer.alloc(0),'unknown']
]) test(desc,async()=>{
  const result=await inspectGPS(new Blob([file]));
  assert.equal(result.result,expected);
  assert.deepEqual(Object.keys(result).sort(),['kind','result']);
});
test('Cancellation and unreadable files fail closed',async()=>{
  const controller=new AbortController();
  controller.abort();
  assert.equal((await inspectGPS(new Blob([jpeg()]),controller.signal)).result,'unknown');
  assert.equal((await inspectGPS({size:100,slice(){throw Error('unavailable')}})).result,'unknown');
});
test('Seek past a large mdat without reading its payload',async()=>{
  const type=box('ftyp','qt  ',n32(0));
  const length=5*1024**3;
  const size=Buffer.alloc(8);size.writeBigUInt64BE(BigInt(length));
  const start=join(type,n32(1),'mdat',size);
  const end=box('moov',box('trak',box('mdia',box('hdlr',n32(0),n32(0),'vide'))),xyz(coords));
  let reads=0;
  const video={size:type.length+length+end.length,slice(i,j){
    reads+=j-i;
    if(i<start.length) return new Blob([start.subarray(i,j)]);
    const pos=i-type.length-length;
    assert.ok(pos>=0);
    return new Blob([end.subarray(pos,pos+j-i)]);
  }};
  assert.deepEqual(await inspectGPS(video),{kind:'video',result:'present'});
  assert.ok(reads<512);
});
