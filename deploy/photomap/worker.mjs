// Public application identifiers only. No remote URL, user data or arbitrary
// destination is ever taken from the request, even for a malformed short link.
const PRODUCTS = 'https://apps.apple.com/app/id6784540498';
const SITE = 'https://robincoderzhao.github.io/pinshot-legal/';
const ROUTE = /^\/m\/1\/(t|y)\/(road|paper|relief|night)$/;
const HOST = /^(?=.{4,253}$)(?:(?!-)[a-z0-9-]{1,63}(?<!-)\.)+[a-z]{2,63}$/;
const common = {'Cache-Control':'no-store', 'Referrer-Policy':'no-referrer', 'X-Content-Type-Options':'nosniff'};

export function hosts(env) {
  const values = [env.PINSHOT_MAP_DOMAIN];
  if (env.PINSHOT_MAP_OPEN_DOMAIN) values.push(env.PINSHOT_MAP_OPEN_DOMAIN);
  const valid = values.every(h => typeof h==='string' && HOST.test(h) &&
    !/(^|\.)(example\.(org|com|net)|invalid|test|localhost|local|example)$/.test(h));
  return valid && new Set(values).size===values.length ? values : [];
}

export function association(env) {
  if (!hosts(env).length || !/^[A-Z0-9]{10}\.com\.robin\.gpsimage$/.test(env.PINSHOT_MAP_APP_ID || '')) return null;
  const components = ['t','y'].flatMap(scope =>
    ['road','paper','relief','night'].map(style=>({'/':'/m/1/'+scope+'/'+style})));
  return {applinks:{details:[{appIDs:[env.PINSHOT_MAP_APP_ID], components}]}};
}

function localePrefix(header) {
  const tag = (header || '').split(/[,;]/)[0].trim().toLowerCase();
  if (/^zh-(?:hant|tw|hk|mo)(?:-|$)/.test(tag)) return 'zh-hant/';
  const lang = tag.split('-')[0];
  return ['zh','es','fr','ja'].includes(lang) ? lang+'/' : '';
}

function product(env) {
  // Add a campaign or custom product page only when assigned in App Store Connect.
  const url = new URL(PRODUCTS);
  if (env.PINSHOT_MAP_CAMPAIGN === 'photomap') {
    url.pathname = '/app/apple-store/id6784540498';
    url.search = 'pt=129079916&ct=photomap&mt=8';
  }
  if (/^[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}$/i.test(env.PINSHOT_MAP_PPID || ''))
    url.searchParams.set('ppid', env.PINSHOT_MAP_PPID);
  return url.href;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const head = request.method === 'HEAD';
    function reply(text,status,extra={}) {
      return new Response(head ? null : text,{status,headers:{...common,...extra}});
    }
    const redirect = location=>reply(null,302,{Location:location,'Vary':'User-Agent, Accept-Language'});
    if (!head && request.method!=='GET') return reply('Method not allowed',405,{'Allow':'GET, HEAD'});
    if (url.protocol!=='https:' || url.port || url.username || url.password) return reply('Bad request',400);
    const config = association(env);
    const domains = hosts(env);
    if (domains.length && !domains.includes(url.hostname)) return reply('Unrecognized host',404);
    if (url.pathname==='/.well-known/apple-app-site-association' || url.pathname==='/apple-app-site-association') {
      if (url.search || !config) return reply('Not configured',404);
      return reply(JSON.stringify(config),200,{'Content-Type':'application/json', 'Cache-Control':'public, max-age=300'});
    }
    if (!url.pathname.startsWith('/m/')) return reply('Not found',404);
    if (!config) return redirect(PRODUCTS);
    const landing = SITE+localePrefix(request.headers.get('Accept-Language'))+'photomap/';
    const match = url.pathname.match(ROUTE);
    if (!match || url.search || url.hash) return redirect(landing);
    if (env.PINSHOT_MAP_LIVE !== '1') return redirect(PRODUCTS);
    const preview = landing+'?scope='+match[1]+'&style='+match[2];
    const ua = request.headers.get('User-Agent') || '';
    const apple = /iPhone|iPad|Macintosh|iPod/i.test(ua);
    const embedded = /MicroMessenger|Weibo|QQ\/|Instagram|FBAN|FBAV|Bytedance|Aweme|TikTok|XiaoHongShu|WhatsApp|Twitter|bot\b|spider|crawler|preview/i.test(ua);
    // A deliberate tap on the alternate host must never cycle back to the
    // preview page. The OS has already had a chance to handle the universal link.
    if (!apple || (/Android/i.test(ua)) || (embedded && url.hostname===domains[0])) return redirect(preview);
    return redirect(product(env));
  }
};
