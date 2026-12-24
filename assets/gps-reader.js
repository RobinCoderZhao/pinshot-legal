// Read only the specified metadata structures. Never return coordinates or file identifiers.
const LIMIT = 2 * 1024 * 1024;
const textDecoder = new TextDecoder('latin1');
function requireValid(ok) {
  if (!ok) throw new Error('Unrecognized metadata');
}
function part(view, start, size = view.byteLength - start) {
  requireValid(start >= 0 && size >= 0 && start + size <= view.byteLength);
  return new DataView(view.buffer, view.byteOffset + start, size);
}
const text = (v, start, length) => textDecoder.decode(part(v, start, length));

function exif(tiff) {
  const little = tiff.getUint16(0) === 0x4949;
  const word = offset => tiff.getUint16(offset, little);
  const long = offset => tiff.getUint32(offset, little);
  requireValid((little || word(0) === 0x4d4d) && word(2) === 42);
  function tags(offset) {
    const count = word(offset);
    requireValid(offset >= 8 && count <= 1024 && offset + 2 + 12 * count <= tiff.byteLength);
    const result = new Map();
    for (let i = 0; i < count; i++) {
      const entry = offset + 2 + 12 * i;
      result.set(word(entry), entry);
    }
    return result;
  }
  const gps = tags(long(4)).get(0x8825);
  if (!gps) return false;
  requireValid(word(gps + 2) === 4 && long(gps + 4) === 1);
  const fields = tags(long(gps + 8));
  if (![1, 2, 3, 4].some(tag => fields.has(tag))) return false;
  // An altitude, time or single coordinate is not a latitude/longitude pair.
  function coordinate(key, directions, max) {
    const ref = fields.get(key - 1), value = fields.get(key);
    requireValid(ref && value && word(ref + 2) === 2 && long(ref + 4) === 2);
    requireValid(directions.includes(text(tiff, ref + 8, 1)) && word(value + 2) === 5 && long(value + 4) === 3);
    const start = long(value + 8);
    requireValid(start >= 8);
    const [d, m, s] = [0, 8, 16].map(n => long(start + n) / long(start + n + 4));
    requireValid(m < 60 && s < 60 && d + m / 60 + s / 3600 <= max);
  }
  coordinate(2, 'NS', 90);
  coordinate(4, 'EW', 180);
  return true;
}

function jpeg(view) {
  let i = 2, frame = false, found;
  while (i < view.byteLength) {
    requireValid(view.getUint8(i++) === 255);
    while (view.getUint8(i) === 255) i++;
    const marker = view.getUint8(i++), length = view.getUint16(i);
    requireValid(length >= 2 && i + length <= view.byteLength);
    if (marker === 0xda) {
      requireValid(frame && length >= 6);
      return found === true;
    }
    if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker)) {
      requireValid(length >= 8 && view.getUint16(i + 3) && view.getUint16(i + 5));
      frame = true;
    }
    if (marker === 0xe1 && length >= 8 && text(view, i + 2, 6) === 'Exif\0\0') {
      requireValid(found === undefined);
      found = exif(part(view, i + 8, length - 8));
    }
    i += length;
  }
  throw new Error('Incomplete header');
}

// ISO BMFF boxes in both HEIF and QuickTime. Skip image/video payloads by offset.
function boxReader(read) {
  let remaining = 512;
  return async function boxes({start, end}, skip = 0) {
    const entries = [];
    start += skip;
    requireValid(start <= end);
    while (start < end) {
      requireValid(--remaining >= 0 && end - start >= 8);
      const v = await read(start, Math.min(16, end - start));
      const short = v.getUint32(0), size = short === 1 ? Number(v.getBigUint64(8)) : short || end - start;
      const header = short === 1 ? 16 : 8;
      requireValid(Number.isSafeInteger(size) && size >= header && size <= end - start);
      entries.push({type: text(v, 4, 4), id: v.getUint32(4), start: start + header, end: start + size});
      start += size;
    }
    return entries;
  };
}

async function heif(root, boxes, data) {
  const meta = root.find(x => x.type === 'meta');
  const items = await boxes(meta, 4);
  const info = items.find(x => x.type === 'iinf');
  const header = await data(info, 8);
  const version = header.getUint8(0);
  const entries = await boxes(info, version ? 8 : 6);
  requireValid(entries.length && entries.length === (version ? header.getUint32(4) : header.getUint16(4)));
  let id;
  for (const entry of entries) {
    const v = await data(entry, 14), ver = v.getUint8(0);
    requireValid(entry.type === 'infe' && (ver === 2 || ver === 3));
    if (text(v, ver === 2 ? 8 : 10, 4) !== 'Exif') continue;
    requireValid(id === undefined);
    id = ver === 2 ? v.getUint16(4) : v.getUint32(4);
  }
  const loc = items.find(x => x.type === 'iloc');
  requireValid(loc && root.some(x => x.type === 'mdat'));
  if (id === undefined) return false;
  const v = await data(loc), ver = v.getUint8(0);
  requireValid(ver <= 2);
  let cursor = 4;
  function number(width) {
    requireValid(width <= 8);
    let value = 0;
    for (let i = 0; i < width; i++) value = 256 * value + v.getUint8(cursor++);
    requireValid(Number.isSafeInteger(value));
    return value;
  }
  const sizes = number(1), offsets = number(1), idWidth = ver === 2 ? 4 : 2;
  const count = number(idWidth);
  requireValid(count <= 1024);
  for (let i = 0; i < count; i++) {
    const item = number(idWidth), method = ver ? number(2) & 15 : 0, external = number(2);
    const base = number(offsets >> 4), n = number(2);
    const indexWidth = ver ? offsets & 15 : 0;
    if (item !== id) {
      cursor += n * (indexWidth + (sizes >> 4) + (sizes & 15));
      continue;
    }
    // Common single-extent, self-contained Apple HEIC files only.
    requireValid(!external && method === 0 && n === 1);
    number(indexWidth);
    const start = base + number(sizes >> 4), length = number(sizes & 15);
    requireValid(length >= 12 && root.some(b => b.type === 'mdat' && start >= b.start && start + length <= b.end));
    const payload = await data({start, end:start + length});
    return exif(part(payload, 4 + payload.getUint32(0)));
  }
  throw new Error('Missing Exif item');
}

function iso6709(value) {
  const match = value.trim().match(/^([+-]\d{2}(?:\.\d+)?)([+-]\d{3}(?:\.\d+)?)(?:[+-]\d+(?:\.\d+)?)?(?:CRS[^/]{1,40})?\/?\0*$/);
  requireValid(match && Math.abs(Number(match[1])) <= 90 && Math.abs(Number(match[2])) <= 180);
  return true;
}

async function keyedLocation(meta, boxes, data) {
  const children = await boxes(meta, (await data(meta, 4)).getUint32(0) === 0 ? 4 : 0);
  const keys = children.find(x => x.type === 'keys');
  if (!keys) return false;
  const v = await data(keys), count = v.getUint32(4);
  requireValid(count <= 1024);
  let cursor = 8;
  for (let id = 1; id <= count; id++) {
    const n = v.getUint32(cursor);
    requireValid(n >= 8 && n <= v.byteLength - cursor);
    if (text(v, cursor + 4, 4) === 'mdta' && text(v, cursor + 8, n - 8) === 'com.apple.quicktime.location.ISO6709') {
      for (const list of children.filter(x => x.type === 'ilst')) {
        for (const item of await boxes(list)) {
          if (item.id !== id) continue;
          const entry = (await boxes(item)).find(x => x.type === 'data');
          requireValid(entry && entry.end - entry.start <= 1536);
          const v = await data(entry);
          return iso6709(text(v, 8, v.byteLength - 8));
        }
      }
      throw new Error('Missing coordinate value');
    }
    cursor += n;
  }
  return false;
}

async function movie(root, boxes, data) {
  const moov = root.find(x => x.type === 'moov');
  const children = await boxes(moov);
  let video = false;
  for (const track of children.filter(x => x.type === 'trak')) {
    const media = (await boxes(track)).find(x => x.type === 'mdia');
    if (!media) continue;
    const handler = (await boxes(media)).find(x => x.type === 'hdlr');
    if (handler && text(await data(handler, 12), 8, 4) === 'vide') video = true;
  }
  requireValid(video && root.some(x => x.type === 'mdat'));
  for (const entry of children.filter(x => x.type === 'udta')) {
    for (const box of await boxes(entry)) {
      if (box.type === '©xyz') {
        requireValid(box.end - box.start <= 1536);
        const v = await data(box);
        return iso6709(text(v, 4, v.getUint16(0)));
      }
      if (box.type === 'loci') {
        const v = await data(box);
        let i = 6;
        while (v.getUint8(i) !== 0) i++;
        i += 2;
        requireValid(i + 12 <= v.byteLength && Math.abs(v.getInt32(i)) <= 180 * 65536 && Math.abs(v.getInt32(i+4)) <= 90 * 65536);
        return true;
      }
      if (box.type === 'meta' && await keyedLocation(box, boxes, data)) return true;
    }
  }
  for (const box of children.filter(x => x.type === 'meta')) {
    if (await keyedLocation(box, boxes, data)) return true;
  }
  return false;
}

// Unsupported formats, truncated/ambiguous metadata and budget overruns must
// remain distinct from supported metadata in which we found no GPS pair.
export async function inspectGPS(file, signal) {
  let kind = 'other';
  let allowance = LIMIT + 65536;
  async function read(start, length) {
    requireValid(!signal?.aborted && Number.isSafeInteger(start) && start >= 0 && length > 0);
    requireValid(start + length <= file.size && length <= LIMIT && (allowance -= length) >= 0);
    const bytes = await file.slice(start, start + length).arrayBuffer();
    requireValid(bytes.byteLength === length && !signal?.aborted);
    return new DataView(bytes);
  }
  const data = (box, max = LIMIT) => {
    if (max === LIMIT) requireValid(box.end - box.start <= LIMIT);
    return read(box.start, Math.min(box.end - box.start, max));
  };
  try {
    const header = await read(0, 12);
    if (header.getUint16(0) === 0xffd8) {
      kind = 'jpeg';
      const ok = jpeg(await read(0, Math.min(file.size, LIMIT)));
      return {kind, result:ok ? 'present':'absent'};
    }
    if (text(header,4,4) !== 'ftyp') return {kind, result:'unknown'};
    const brand = text(header, 8, 4);
    const boxes = boxReader(read);
    const root = await boxes({start:0,end:file.size});
    requireValid(root[0].end - root[0].start >= 8);
    let ok;
    if (['heic','heix','hevc','hevx','mif1'].includes(brand)) {
      kind = 'heic';
      ok = await heif(root,boxes,data);
    } else if (/^(qt  |mp4[12]|isom|iso[2-9]|avc1|M4V )$/.test(brand)) {
      kind = 'video';
      ok = await movie(root,boxes,data);
    } else return {kind,result:'unknown'};
    return {kind,result:ok ? 'present':'absent'};
  } catch {
    return {kind,result:'unknown'};
  }
}
