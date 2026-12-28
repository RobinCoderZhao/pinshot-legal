// Carry only allowlisted, non-personal campaign names across the public site.
// No storage, referrer inspection, network calls or photo data.
(() => {
  const input = new URL(location.href).searchParams;
  const tags = new Map([
    ['youtube', 'pinshot-youtube-202611'],
    ['bilibili', 'pinshot-bili-202611']
  ]);
  const from = input.getAll('from');
  const utm = input.getAll('utm_source');
  let tag, key, value;
  if (from.length === 1 && tags.has(from[0])) {
    [key, value, tag] = ['from', from[0], tags.get(from[0])];
  } else if (!from.length && utm.length === 1 && utm[0] === 'chatgpt.com') {
    [key, value, tag] = ['utm_source', 'chatgpt.com', 'chatgptweb'];
  } else return;

  const root = new URL('../', document.currentScript.src);
  for (const el of document.querySelectorAll('a[href], select[data-language-select] option[value]')) {
    const prop = el.tagName === 'OPTION' ? 'value' : 'href';
    const raw = el.getAttribute(prop);
    if (!raw || raw.startsWith('#') || el.hasAttribute('download')) continue;
    const url = new URL(raw, location.href);
    if (url.origin === 'https://apps.apple.com' &&
        url.pathname.endsWith('/id6784540498') && url.searchParams.has('pt')) {
      url.searchParams.set('ct', tag);
    } else if (url.origin === root.origin && url.pathname.startsWith(root.pathname) &&
               url.pathname.endsWith('/') && !url.search &&
               !/^(privacy|samples|assets)\//.test(url.pathname.slice(root.pathname.length))) {
      url.searchParams.set(key, value);
    } else continue;
    el[prop] = url.href;
  }
})();
