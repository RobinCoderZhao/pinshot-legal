(() => {
  const page = document.querySelector('[data-template]');
  if (!page) return;
  const get = selector => page.querySelector(selector);
  const host = page.dataset.host;
  const openHost = page.dataset.open;
  const linked = new URLSearchParams(location.search);
  const selected = (key, accepted, fallback) => {
    const values = linked.getAll(key);
    return values.length === 1 && accepted.includes(values[0]) ? values[0] : fallback;
  };
  let scope = selected('scope', ['t', 'y'], 't');
  let style = selected('style', ['road', 'paper', 'relief', 'night'], 'paper');
  const other = /Android|Windows|CrOS|Linux|X11/i.test(navigator.userAgent);
  const embedded = /MicroMessenger|Weibo|QQ\/|Instagram|FBAN|FBAV|Bytedance|Aweme|TikTok|XiaoHongShu|WhatsApp|Twitter|bot\b|spider|crawler|preview/i.test(navigator.userAgent);
  const launch = get('[data-launch]');
  const fallback = get('input');
  const status = get('[role="status"]');
  const canonical = new URL(document.querySelector('link[rel=canonical]').href);
  const permalink = () => host ? 'https://' + host + '/m/1/' + scope + '/' + style :
    canonical.href + '?scope=' + scope + '&style=' + style;

  if (other) {
    get('[data-platform]').textContent = get('[data-platform]').dataset.other;
    get('[data-store]').hidden = true;
    document.querySelector('header a[href^="https://apps.apple.com/"]')?.remove();
  }
  // The landing page can also be opened in another language. Carry only the
  // whitelisted pair, never a referrer, coordinates or an incoming URL parameter.
  const alternatives = document.querySelectorAll('option[lang], .footer-languages a[lang]');
  function render() {
    fallback.hidden = true;
    fallback.value = '';
    status.textContent = '';
    const sample = get('.map-sample');
    sample.dataset.period = scope;
    sample.dataset.theme = style;
    for (const b of page.querySelectorAll('[data-scope],[data-style]')) {
      b.setAttribute('aria-pressed', String(b.dataset.scope === scope || b.dataset.style === style));
    }
    get('[data-period-label]').textContent = get('[data-scope][aria-pressed=true]').textContent;
    get('[data-style-label]').textContent = get('[data-style][aria-pressed=true]').textContent;
    get('[data-map-dates]').textContent = scope === 'y' ? '03 · 07 · 11' : '08:10 · 12:45 · 17:20';
    if (openHost && !other && (!embedded || host !== openHost)) {
      launch.href = 'https://' + openHost + '/m/1/' + scope + '/' + style;
      launch.hidden = false;
    }
    const own = new URL(location.href);
    own.search = '?scope=' + scope + '&style=' + style;
    own.hash = '';
    if (own.protocol === 'https:' || own.protocol === 'http:') history.replaceState(null, '', own);
    for (const el of alternatives) {
      const attr = el.tagName === 'OPTION' ? 'value' : 'href';
      const href = new URL(el.getAttribute(attr), location.href);
      href.search = own.search;
      el.setAttribute(attr, href.href);
    }
  }
  page.addEventListener('click', event => {
    const b = event.target.closest('button[data-scope],button[data-style]');
    if (!b) return;
    if (b.dataset.scope) scope = b.dataset.scope;
    if (b.dataset.style) style = b.dataset.style;
    render();
  });
  for (const button of page.querySelectorAll('[data-copy],[data-name]')) {
    button.addEventListener('click', async () => {
      const current = permalink();
      const value = button.dataset.name || current;
      fallback.hidden = true;
      status.textContent = '';
      try {
        await navigator.clipboard.writeText(value);
        if (current === permalink()) status.textContent = page.dataset.done;
      } catch {
        if (current !== permalink()) return;
        fallback.setAttribute('aria-label', button.textContent);
        fallback.value = value;
        fallback.hidden = false;
        fallback.select();
      }
    });
  }
  render();
})();
