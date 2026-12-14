// Use the campaign for the referring channel only on this practice page.
const source = new URLSearchParams(location.search).get('from');
const campaigns = new Map([
  ['youtube', 'pinshot-youtube-202611'],
  ['bilibili', 'pinshot-bili-202611']
]);
if (campaigns.has(source)) {
  for (const link of document.querySelectorAll('main a[href$="/"], .footer-languages a, [data-language-select] option')) {
    const isOption = link.tagName === 'OPTION';
    const page = new URL(isOption ? link.value : link.href, location.href);
    if (!/\/(photo-to-video|camera-gpx)\/$/.test(page.pathname)) continue;
    page.searchParams.set('from', source);
    if (isOption) link.value = page.href;
    else link.href = page.href;
  }
  for (const link of document.querySelectorAll('a[href^="https://apps.apple.com/"]')) {
    const destination = new URL(link.href);
    destination.searchParams.set('ct', campaigns.get(source));
    link.href = destination.href;
  }
}
