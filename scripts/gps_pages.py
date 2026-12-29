"""Public GPS check and search guides. No user-generated data goes in a URL."""
from html import escape
import json
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from gps_copy import CHECK, COPY
from gps_guides import ARTICLES, CLOCK, EXPORT, LANGUAGES, LIMIT, MAC, PAIR, ROUTES, VIDEO, visual
from site_copy import COPY as SITE

TEXT_KEYS = ('sample', 'checking', 'summary', 'limit', 'video', 'other',
             'present', 'absent', 'unknown', 'ifFound', 'ifMissing', 'ifUnknown')


def campaign(store, route):
    url = urlsplit(store)
    args = dict(parse_qsl(url.query))
    args['ct'] = 'gpscheck' if route == CHECK else 'gpsguide'
    return urlunsplit(url._replace(query=urlencode(args)))


def related(locale, section='', *, home=False):
    """Crawlable contextual links, including when JavaScript is off."""
    c = COPY[locale]
    prefix = '' if home else '../'
    articles = ''
    if locale in LANGUAGES:
        for route in ROUTES:
            if route == section:
                continue
            article = ARTICLES[route][locale]
            articles += f'<a href="{prefix}{route}"><span>{escape(article["title"])}</span><span aria-hidden="true">→</span></a>'
    if not articles:
        articles = f'<a href="{prefix}guide/#save">{escape(c["more"])} <span aria-hidden="true">→</span></a>'
    if section == CHECK:
        lead = f'<h2>{escape(c["tips"])}</h2>'
    else:
        lead = f'''<a class="gps-shortcut" href="{prefix}{CHECK}"><span>{escape(c["label"])}</span>
<strong>{escape(c["shortcut"])} <i aria-hidden="true">↗</i></strong>
<p>{escape(c["linkHint"])}</p></a>'''
    return f'<section class="gps-hub wrap" aria-label="{escape(c["tips"])}">{lead}<div class="gps-related">{articles}</div></section>'


def example_link(locale):
    if locale not in LANGUAGES:
        return ''
    label = '两段视频，哪份带定位？试试公开样片' if locale == 'zh-Hans' else 'Which video has GPS? Test two samples'
    return f'<a class="sample-pair-link" href="../{PAIR}">{escape(label)} →</a>'


def promotion(locale, url, intro):
    c = COPY[locale]
    return f'''<section class="gps-next">
<div><h2>{escape(c['fix'])}</h2><p>{escape(intro)}</p></div>
<div class="gps-install"><a class="button" target="_blank" rel="noopener noreferrer" href="{escape(url)}">{escape(SITE[locale]['store'])}</a>
<small>{escape(c['free'])}</small><a href="../guide/#save">{escape(c['more'])} →</a></div></section>'''


def application(locale, store, icon):
    c = COPY[locale]
    export_help = '../' + EXPORT if locale in LANGUAGES else '../guide/#verify'
    heading = escape(c['titleH'])
    if locale.startswith('zh'):
        heading = heading.replace('，','，<br>',1)
    labels = {key:c[key] for key in TEXT_KEYS}
    labels.update(jpeg='JPEG', heic='HEIC / HEIF')
    result_help = ''.join(f'<div><h3>{escape(c[title])}</h3><p>{escape(c[desc])}</p></div>'
                          for title, desc in [('present', 'ifFound'), ('absent','ifMissing'), ('unknown','ifUnknown')])
    answers = ''.join(f'<details><summary>{escape(c[key])}</summary><p>{escape(c[key+"Text"])}</p></details>'
                      for key in ['compare','scope','safety'])
    return f'''<main id="main" class="gps-page">
<div class="wrap">
<section class="gps-hero" id="check">
<div class="gps-intro">
<p class="gps-label">{escape(c['label'])}</p>
<h1>{heading}</h1><p class="gps-lead">{escape(c['lead'])}</p>
<div class="gps-trust">{icon('lock',21)}<div><strong>{escape(c['privacy'])}</strong><p>{escape(c['privacyMore'])}</p></div></div>
</div>
<div class="gps-panel" data-gps-check="{escape(json.dumps(labels, ensure_ascii=False))}">
<div class="gps-drop">
<p data-inactive>{escape(c['blocked'])}</p>
<div class="gps-prompt" hidden>
<div class="gps-mark" aria-hidden="true">{icon('pin',36)}</div>
<h2><span class="gps-pointer">{escape(c['drop'])}</span><span class="gps-touch">{escape(c['mobile'])}</span></h2><p class="gps-formats">JPEG · HEIC · MOV · MP4 · M4V</p>
<label class="button gps-select">{escape(c['choose'])}<input type="file" accept=".jpg,.jpeg,.heic,.heif,.mov,.mp4,.m4v,image/jpeg,image/heic,image/heif,video/mp4,video/quicktime,video/x-m4v" multiple aria-label="{escape(c['choose'])}" aria-describedby="gps-cap gps-note"></label>
<small id="gps-cap">{escape(c['cap'])}</small>
<button type="button" class="gps-demo" data-example>{escape(c['demo'])} <span aria-hidden="true">→</span></button>
</div>
<div class="gps-results" hidden>
<h2 role="status" aria-live="polite" tabindex="-1"></h2><ol></ol>
<p class="gps-advice"></p>
<div class="gps-result-links" hidden>
<a class="gps-save-link" data-found href="{export_help}">{escape(c['checkExport'])} →</a>
<a class="gps-save-link" data-unknown href="#check-original">{escape(c['checkAgain'])} ↓</a>
<a class="gps-save-link" data-missing href="../missing-location/">{escape(c['addLocation'])} →</a>
<div data-install><a class="button" href="{escape(store)}" rel="noopener noreferrer" target="_blank">{escape(SITE[locale]['store'])} ↗</a>
<small>{escape(c['free'])}</small></div>
</div>
<button class="gps-demo" type="button" data-clear>{escape(c['clear'])}</button>
</div></div><p class="gps-note" id="gps-note">{escape(c['chooseNote'])}</p>{example_link(locale)}
</div>
</section>
<section class="gps-how"><h2>{escape(c['explain'])}</h2><div>{result_help}</div></section>
<section class="gps-faq" id="check-original"><h2>{escape(c['checkAgain'])}</h2><p>{escape(c['checkOriginal'])}</p></section>
<section class="gps-faq"><h2>{escape(c['faqTitle'])}</h2><div>{answers}</div></section>
<div id="save-help">{promotion(locale, store, c['fixText'])}</div>
</div>
{related(locale, CHECK)}
</main>'''


def article(locale, route, root, store, icon):
    a = ARTICLES[route][locale]
    action = '../camera-gpx/' if route == CLOCK else '../' + CHECK
    steps = ''.join(f'<li><h3>{escape(title)}</h3><p>{escape(body)}</p></li>' for title, body in a['steps'])
    cases = ''.join(f'<div><h3>{escape(title)}</h3><p>{escape(body)}</p></div>' for title, body in a['cases'])
    dest, label = a['practice']
    title = escape(a['title'])
    if locale == 'zh-Hans' and '，' in title:
        title = title.replace('，','，<wbr>')
    sources = ''.join(f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(name)} ↗</a>'
                      for url, name in a['sources'])
    return f'''<main id="main" class="gps-page">
<div class="wrap"><article>
<div class="gps-hero gps-question">
<div class="gps-intro"><p class="gps-label">{escape(a['topic'])}</p>
<h1>{title}</h1>
<p class="gps-lead">{escape(a['description'])}</p>
<div class="gps-links"><a class="button" href="{action}">{escape(a['action'])} →</a><a href="{escape(dest)}">{escape(label)}</a></div>
</div>
{visual(route,locale,root,icon,store)}
</div>
<section class="gps-steps"><h2>{escape(a['heading'])}</h2><ol>{steps}</ol></section>
<section class="gps-how"><h2>{escape(a['decision'])}</h2><div>{cases}</div></section>
{promotion(locale,store,a['tip'])}
{f'<div class="gps-sources">{sources}</div>' if sources else ''}
</article></div>
{related(locale, route)}
</main>'''
