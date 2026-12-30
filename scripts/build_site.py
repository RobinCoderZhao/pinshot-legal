#!/usr/bin/env python3
"""Build static six-language product/guide pages while retaining the bilingual GPX demos."""
from pathlib import Path
from functools import lru_cache
from html import escape
import json
import hashlib
import migration_content
import photomap
import field_guides
import sd_import
import rescue
import gps_pages as gps
from first_location import tutorial_sections
from site_copy import COPY, LOCALES
from search_assets import PUBLIC, video_data, write_sitemap

ROOT = Path(__file__).resolve().parents[1]
STORE = 'https://apps.apple.com/app/id6784540498'
WEBSITE_STORE = json.loads((ROOT/'scripts/campaign_links.json').read_text())['website']
APP = json.loads((ROOT/'scripts/app_guide_copy.json').read_text())['languages']
ASSET_VERSIONS = {name: hashlib.sha256((ROOT/'assets'/name).read_bytes()).hexdigest()[:12] for name in ['site.css','site.js','gps-check.js','gps.css','lesson-source.js','allowance.js','example-gps.js','photomap.js','photomap.css']}
PATHS = {
 'image':'<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8" cy="8" r="1.5"/><path d="m3 17 6-6 5 5 3-3 4 4"/>',
 'pin':'<path d="M20 10c0 6-8 11-8 11S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
 'check':'<path d="m5 12 4 4L19 6"/>',
 'route':'<circle cx="5" cy="5" r="2"/><circle cx="19" cy="19" r="2"/><path d="M7 5h9a4 4 0 0 1 0 8H8a3 3 0 0 0 0 6h9"/>',
 'lock':'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 'menu':'<path d="M4 7h16M4 12h16M4 17h16"/>',
}

def icon(name,size=22):
 return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{PATHS[name]}</svg>'

def button(label,css=''):
 return f'<a class="button {css}" href="{escape(WEBSITE_STORE,quote=True)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a>'

def root_for(locale,section=''):
 return '../' * (bool(LOCALES[locale]['path']) + bool(section)) or './'

def relative(locale,section='',root='./'):
 # The detailed migration videos remain bilingual; other locales get their
 # translated GPX instructions and explicitly labelled links to those demos.
 if section in gps.ROUTES and locale not in gps.LANGUAGES:
  if section == gps.MAC:
   return root+LOCALES[locale]['path']+'guide/#files'
  if section == gps.LIMIT:
   return root+LOCALES[locale]['path']+'#pro'
  if section == gps.CLOCK:
   return root+LOCALES[locale]['path']+'guide/#pair'
  return root+LOCALES[locale]['path']+gps.CHECK
 if section == sd_import.ROUTE and locale not in field_guides.LANGUAGES:
  return root+LOCALES[locale]["path"]+"guide/#files"
 if section in field_guides.ROUTES and locale not in field_guides.LANGUAGES:
  anchor = 'travel-photo-location' if field_guides.ROUTES[section] == 'travel' else 'gpx-camera-photo'
  return root+LOCALES[locale]['path']+'guide/#'+anchor
 if section=='gpx-migration/' and locale not in ('en','zh-Hans'):
  return root+LOCALES[locale]['path']+'guide/#gpx'
 return root+LOCALES[locale]['path']+section

# Last substantive content edits. Rebuilds, shared CSS and the current date do not advance these.
CONTENT_DATES = {
 gps.MAC: '2026-12-29', gps.LIMIT: '2026-12-29', gps.PAIR: '2026-12-28',
 '': '2026-12-30', 'guide/': '2026-12-30',
 'missing-location/': '2026-12-24', 'sd-card-import/': '2026-12-24',
 'gpx-migration/': '2026-12-24', 'photo-to-video/': '2026-12-24', 'camera-gpx/': '2026-12-24',
 'gps-check/': '2026-12-29', 'video-gps-iphone/': '2026-12-24',
 'gpx-time-offset/': '2026-12-24', 'apple-photos-export-gps/': '2026-12-24',
 'privacy/': '2026-12-30', 'privacy/terms.html': '2026-12-30', photomap.ROUTE:'2026-12-30',
}

def modified(locale, section):
 return CONTENT_DATES[section]

@lru_cache(maxsize=None)
def film(locale, section):
 if section == rescue.ROUTE:
  label = rescue.COPY[locale]['video']
 elif section == gps.VIDEO:
  label = gps.ARTICLES[section][locale]['videoTitle']
 elif section == sd_import.ROUTE:
  label = sd_import.COPY[locale]['label']
 elif section == 'gpx-migration/':
  label = migration_content.COPY['zh' if locale == 'zh-Hans' else 'en']['video_label']
 else:
  return None
 return video_data(section, locale, label)

def app_name(locale):
 return {'zh-Hans':'影像轨迹 - GPS轨迹记录与照片定位',
         'zh-Hant':'影像轨迹 - GPS軌跡記錄與照片定位'}.get(locale, 'PinShot - GPS Photo Geotagger')

def document_head(locale,section='',title=None,description=None,share_image='images/travel-lake.jpg'):
 c=COPY[locale];root=root_for(locale,section);path=LOCALES[locale]['path']+section
 title=title or (c['guide_title'] if section else c['title'])
 description=description or (c['guide_intro'] if section else c['description'])
 bilingual = section in ('gpx-migration/', sd_import.ROUTE) or section in field_guides.ROUTES or section in gps.ROUTES
 alternates = field_guides.LANGUAGES if bilingual else LOCALES
 links=''.join(f'<link rel="alternate" hreflang="{lang}" href="{PUBLIC+LOCALES[lang]["path"]+section}">' for lang in alternates)
 schema={'@context':'https://schema.org','@type':'SoftwareApplication','name':'PinShot','inLanguage':locale,'applicationCategory':'PhotographyApplication','operatingSystem':'iOS 17.0 or later; iPadOS 17.0 or later; macOS 14.0 or later','url':PUBLIC+path,'downloadUrl':STORE,'description':description}
 schema.update({'@id':PUBLIC+'#pinshot', 'name':app_name(locale), 'alternateName':'PinShot',
                'identifier':'6784540498', 'sameAs':STORE,'image':PUBLIC+'assets/images/app-icon.png',
                'isAccessibleForFree':True,'offers':{'@type':'Offer','price':'0','priceCurrency':'USD'}})
 extra = ''
 policy = ''
 if section in gps.ROUTES or section == gps.CHECK:
  extra = f'<link rel="stylesheet" href="{root}assets/gps.css?v={ASSET_VERSIONS["gps.css"]}">'
 if section == photomap.ROUTE:
  extra += f'<link rel="stylesheet" href="{root}assets/photomap.css?v={ASSET_VERSIONS["photomap.css"]}"><script defer src="{root}assets/photomap.js?v={ASSET_VERSIONS["photomap.js"]}"></script>'
 if section in (gps.CHECK, photomap.ROUTE):
  policy = """<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'none'; form-action 'none'; base-uri 'none'; object-src 'none'"><meta name="referrer" content="no-referrer">"""
 if section in (gps.LIMIT, gps.PAIR):
  script = 'allowance.js' if section == gps.LIMIT else 'example-gps.js'
  extra += f'<script type="module" src="{root}assets/{script}?v={ASSET_VERSIONS[script]}"></script>'
 if section and section != gps.CHECK:
  schema = {'@context':'https://schema.org','@type':'TechArticle','headline':title,'url':PUBLIC+path,
            'inLanguage':locale,'description':description,'image':PUBLIC+'assets/'+share_image,
            'author':{'@type':'Organization','name':'PinShot','url':PUBLIC},
            'dateModified':modified(locale, section),
            'about':{'@type':'SoftwareApplication','@id':PUBLIC+'#pinshot','name':app_name(locale),'sameAs':STORE}}
  if video := film(locale, section):
   schema['video'] = video
 if section == gps.CHECK:
  extra += f'<script type="module" src="{root}assets/gps-check.js?v={ASSET_VERSIONS["gps-check.js"]}"></script>'
  schema = {'@context':'https://schema.org','@type':'WebApplication','name':title,'url':PUBLIC+path,
            'inLanguage':locale,'description':description,'applicationCategory':'UtilitiesApplication',
            'operatingSystem':'Any','offers':{'@type':'Offer','price':'0','priceCurrency':'USD'}}
 return f'''<!doctype html>
<html lang="{locale}"><head>
<meta charset="utf-8">{policy}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description,quote=True)}">
<meta name="robots" content="max-image-preview:large, max-video-preview:-1">
<meta name="theme-color" content="#f8f7f3"><meta name="color-scheme" content="light">
<link rel="canonical" href="{PUBLIC+path}">{links}<link rel="alternate" hreflang="x-default" href="{PUBLIC+section}">
<meta property="og:type" content="{'article' if schema['@type']=='TechArticle' else 'website'}"><meta property="og:site_name" content="PinShot"><meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{PUBLIC+path}"><meta property="og:image" content="{PUBLIC}assets/{share_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{root}assets/images/app-icon.png"><link rel="apple-touch-icon" href="{root}assets/images/app-icon.png">
<link rel="stylesheet" href="{root}assets/site.css?v={ASSET_VERSIONS["site.css"]}"><script src="{root}assets/lesson-source.js?v={ASSET_VERSIONS["lesson-source.js"]}" defer></script><script src="{root}assets/site.js?v={ASSET_VERSIONS["site.js"]}" defer></script>{extra}
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head><body><a class="skip-link" href="#main">{escape(c['skip'])}</a>'''

def header(locale,section=''):
 c=COPY[locale];root=root_for(locale,section);home=relative(locale,root=root)
 nav=''.join(f'<a href="{home if section else ""}#{anchor}">{escape(label)}</a>' for anchor,label in zip(['how-it-works','the-app','pro','faq'],c['nav']))
 check_link = relative(locale,gps.CHECK,root) if section != gps.CHECK else '#check'
 nav += f'<a class="check-nav" href="{check_link}">{escape(gps.COPY[locale]["nav"])}</a>'
 options=''.join(f'<option value="{relative(lang,section,root)}" lang="{lang}"'+(' selected' if lang==locale else '')+f'>{config["label"]}</option>' for lang,config in LOCALES.items())
 return f'''<header class="site-header"><div class="wrap header-inner">
<a class="brand" href="{home}" aria-label="PinShot {escape(c['home'],quote=True)}"><img src="{root}assets/images/app-icon.png" width="37" height="37" alt=""><span>PinShot<small>{escape(c['brand_small'])}</small></span></a>
<nav class="desktop-nav" aria-label="{escape(c['nav_label'],quote=True)}">{nav}</nav>
<div class="header-actions"><label class="language-select"><span class="sr-only">{escape(c['language_label'])}</span><select data-language-select aria-label="{escape(c['language_label'],quote=True)}">{options}</select></label>{button(c['download'],'small dark')}<button class="mobile-toggle" data-menu-toggle aria-controls="mobile-navigation" aria-expanded="false" aria-label="{escape(c['menu'],quote=True)}">{icon('menu')}</button></div>
</div><nav id="mobile-navigation" class="mobile-nav" aria-label="{escape(c['nav_label'],quote=True)}" hidden>{nav}</nav></header>'''

def footer(locale,section=''):
 c=COPY[locale];root=root_for(locale,section);home=relative(locale,root=root)
 language_links=' · '.join(f'<a href="{relative(lang,section,root)}" lang="{lang}">{config["label"]}</a>' for lang,config in LOCALES.items())
 return f'''<footer class="site-footer"><div class="wrap"><div class="footer-top"><a class="brand" href="{home}"><img src="{root}assets/images/app-icon.png" width="29" height="29" alt="">PinShot</a><nav class="footer-links" aria-label="{escape(c['nav_label'],quote=True)}"><a href="{relative(locale,'guide/',root)}">{escape(c['guide'])}</a><a href="{relative(locale,'gpx-migration/',root)}">{escape(c['gpx_link'])}</a><a href="{relative(locale,gps.CHECK,root)}">{escape(gps.COPY[locale]["shortcut"])}</a><a href="{root}privacy/?lang={locale}">{escape(c['privacy_link'])}</a><a href="{root}privacy/terms.html?lang={locale}">{escape(c['terms_link'])}</a><a href="mailto:414108176@qq.com">{escape(c['contact'])}</a></nav></div><nav class="footer-languages" aria-label="{escape(c['language_label'],quote=True)}">{language_links}</nav><div class="footer-bottom"><p>{escape(c['footer_note'])}</p><span>© 2026 PinShot</span></div></div></footer></body></html>'''

def paragraphs(value):
 return ''.join('<p>'+escape(part)+'</p>' for part in value.split('\n\n'))

def release_highlights(locale):
 c=COPY[locale];a=APP[locale]
 def link(target,art,label,summary):
  return f'''<a class="release-link" href="guide/#{target}">{icon(art,26)}
<span><strong>{escape(label)} <span aria-hidden="true">→</span></strong>
<span>{escape(summary)}</span></span></a>'''
 return f'''<section class="release-strip wrap" id="release-1-6">
<h2>PinShot 1.6.0+</h2>
{link('place','pin',a['help_place_title'],c['place_summary'])}
{link('save','check',a['gps_library_only'],c['save_summary'])}
</section>
<section class="release-strip wrap" id="release-1-5">
<h2>PinShot 1.5.0+</h2>
{link('files','image',c['import_label'],c['import_summary'])}
{link('journeys','route',c['journeys_label'],c['journeys_summary'])}
</section>'''

def source_cards(locale):
 a=APP[locale]
 return '<div class="source-cards">'+''.join(f'<article><h3>{escape(a[title])}</h3><p>{escape(a[body])}</p></article>' for title,body in [('unified_mode_auto','unified_auto_explanation'),('unified_mode_tracks','unified_tracks_explanation'),('unified_mode_photos','unified_photos_explanation')])+'</div><p class="source-warning">'+escape(a['unified_estimate_notice'])+'</p>'

def flow_illustration(locale):
 c=COPY[locale];a=APP[locale]
 return f'''<figure class="flow-figure"><figcaption>{escape(c['flow_note'])}</figcaption><div class="flow-card"><div>{icon('image',30)}<strong>{escape(a['unified_select'])}</strong></div><div>{icon('pin',30)}<strong>{escape(a['unified_preview'])}</strong><small>{escape(a['unified_mode_auto'])}</small></div><div>{icon('check',30)}<strong>{escape(a['workspace_start_save_title'])}</strong></div><p>1.6.0+ · {escape(a['workspace_start_save_detail'])}</p></div></figure>'''

def home_page(locale):
 c=COPY[locale];a=APP[locale];root=root_for(locale)
 step_data=[('image',a['unified_select'],c['choose_detail']),('pin',a['unified_preview'],a['workspace_start_review_detail']),('check',a['workspace_start_save_title'],'1.6.0+ · '+a['workspace_start_save_detail'])]
 practice = field_guides.lesson_links(locale)
 practice = f'<p class="workflow-bottom">{practice}</p>' if practice else ''
 steps=''.join(f'<article class="step"><div class="step-icon">{icon(name,28)}</div><h3>{escape(title)}</h3><p>{escape(body)}</p></article>' for name,title,body in step_data)
 tabs=''.join(f'<button role="tab" id="tab-{key}" aria-controls="panel-{key}" aria-selected="{str(key=="tag").lower()}" tabindex="{0 if key=="tag" else -1}">{escape(label)}</button>' for key,label in zip(['record','tag','track'],c['tab_names']))
 panels='';image_locale='zh' if locale.startswith('zh') else 'en'
 for key,title,body in [('record',c['record_title'],c['record_body']),('tag',c['workflow_title'],c['description']),('track',c['track_title'],c['track_body'])]:
  visual=flow_illustration(locale) if key=='tag' else f'<figure class="phone-figure"><div class="phone-shell"><img src="{root}assets/images/app-{key}-{image_locale}.jpg" width="1284" height="2778" loading="lazy" decoding="async" alt="{escape(title,quote=True)}"></div><figcaption>{escape(c["screen_note"])}</figcaption></figure>'
  panels+=f'<div class="app-panel" id="panel-{key}" role="tabpanel" aria-labelledby="tab-{key}" tabindex="0"'+(' hidden' if key!='tag' else '')+f'><div class="app-panel-copy"><h3>{escape(title)}</h3><p>{escape(body)}</p><a class="text-link" href="guide/">{escape(c["guide"])}</a></div>{visual}</div>'
 answers=[c['old_photos'],c['originals'],a['unified_tracks_explanation']+' '+a['unified_photos_explanation'],a['help_workspace_files_description_ios']+' '+a['help_workspace_files_description_mac'],c['no_image_recognition'],c['free_body']+' '+c['pro_body']]
 faqs=''.join(f'<details><summary>{escape(q)}</summary><p>{escape(answer)}</p></details>' for q,answer in zip(c['faq_questions'],answers))
 faqs+=f'<details><summary>{escape(c["gpx_title"])}</summary><p>{escape(c["gpx_body"])}</p><a class="text-link" href="guide/#gpx">{escape(c["gpx_link"])}</a></details>'
 return document_head(locale)+header(locale)+f'''<main id="main" class="product-page">
<section class="hero wrap"><div class="hero-grid"><div class="hero-copy"><p class="eyebrow">{escape(app_name(locale))}</p><h1>{c['hero_title']}</h1><p class="hero-description">{escape(c['description'])}</p><div class="hero-actions">{button(c['store'])}<a class="text-link" href="{rescue.ROUTE}">{escape(rescue.COPY[locale]['link'])} →</a></div><p class="device-note">{escape(c['devices'])}</p><p class="prerequisite"><a class="text-link" href="{relative(locale,gps.LIMIT,root)}">{escape(c['allowance_note'])} →</a></p></div><div class="hero-art"><div class="travel-photo"><img src="{root}assets/images/travel-lake.jpg" width="1536" height="1024" fetchpriority="high" alt="{escape(c['photo_alt'],quote=True)}"></div><span class="photo-note">{escape(c['photo_note'])}</span></div></div></section>
{release_highlights(locale)}
<p class="workflow-bottom wrap"><a class="text-link" href="photomap/">{escape(photomap.texts[locale]['nav'])} →</a></p>
{gps.related(locale, home=True)}
<section class="section workflow wrap" id="how-it-works"><div class="section-heading"><h2>{escape(c['workflow_title'])}</h2><p>{escape(c['workflow_lead'])}</p></div><div class="steps">{steps}</div><div class="workflow-bottom guide-shortcuts"><a class="text-link" href="guide/#pair">{escape(a['help_pair_title'])} · 1.6.0+</a><a class="text-link" href="guide/#verify">{escape(a['gps_verify'])} · 1.6.0+</a><a class="text-link" href="guide/">{escape(c['guide'])}</a></div><h2 class="sources-heading">{escape(c['sources_title'])}</h2>{source_cards(locale)}{practice}</section>
<section class="app-section" id="the-app"><div class="wrap"><div class="section-heading"><h2>{escape(c['app_title'])}</h2><div class="tab-list" role="tablist" aria-label="{escape(c['nav'][1],quote=True)}" data-tabs>{tabs}</div></div>{panels}</div></section>
<section class="section privacy-section wrap"><div class="privacy-art" aria-hidden="true"><div class="lock-tile">{icon('lock',66)}</div></div><div class="privacy-copy"><h2>{escape(c['privacy_title'])}</h2><p>{escape(c['privacy_body'])}</p><p>{escape(c['privacy_services'])}</p><a class="text-link" href="{root}privacy/?lang={locale}">{escape(c['privacy_link'])}</a></div></section>
<section class="plans-section wrap" id="pro"><div class="plans-heading"><h2>{escape(c['plans_title'])}</h2></div><div class="plans-grid"><article class="plan-card"><h3>{escape(c['free_name'])}</h3><p>{escape(c['free_body'])}</p>{button(c['download'],'light')}</article><article class="plan-card pro"><h3>PinShot Pro</h3><p>{escape(c['pro_body'])}</p>{button(c['store'],'white')}</article></div><p class="plan-legal">{escape(c['plan_legal'])}</p>
{f'<p class="plan-legal"><a class="text-link" href="{gps.LIMIT}">{escape(gps.ARTICLES[gps.LIMIT][locale]["title"])} →</a></p>' if locale in gps.LANGUAGES else ''}</section>
<section class="section faq-section wrap" id="faq"><div class="faq-intro"><h2>{escape(c['faq_title'])}</h2><a class="text-link" href="mailto:414108176@qq.com">{escape(c['contact'])}</a></div><div class="faq-list">{faqs}</div></section>
<section class="closing wrap"><div><h2>{escape(c['workflow_title'])}</h2><p>{escape(c['choose_detail'])}</p></div>{button(c['store'],'white')}</section></main>'''+footer(locale)

def guide_page(locale):
 c=COPY[locale];a=APP[locale];root=root_for(locale,'guide/')
 sections=list(tutorial_sections(locale, WEBSITE_STORE))
 if locale in field_guides.LANGUAGES:
  for index, route in enumerate(field_guides.ROUTES):
   anchor, title, body = sections[index]
   label = '下载样片跟做' if locale == 'zh-Hans' else 'Practice with sample files'
   sections[index] = (anchor, title, body + f'<p><a class="text-link" href="../{route}">{label} →</a></p>')
 sections.append(('choose',c['workflow_title'],flow_illustration(locale)+paragraphs(c['choose_detail'])+paragraphs(a['workspace_start_review_detail'])+paragraphs(c['prerequisite'])))
 def more_help(route):
  if locale not in gps.LANGUAGES:
   return ''
  label = escape(gps.ARTICLES[route][locale]['title'])
  return f'<p><a class="text-link" href="../{route}">{label} →</a></p>'
 def versioned(key,title,content):
  sections.append((key,title+' · 1.6.0+',content))
 versioned('place',a['help_place_title'],paragraphs(a['help_place_info']))
 versioned('pair',a['help_pair_title'],paragraphs(a['help_pair_info'])+more_help(gps.CLOCK))
 issues=''.join(f'<li>{escape(a[key])}</li>' for key in ('gps_time_help','gps_track_range','gps_track_gap'))
 versioned('diagnose',c['diagnose'],f'<ul>{issues}</ul>'+paragraphs(c['old_photos']))
 save='<h3>'+escape(a['gps_keep_copy'])+'</h3>'+paragraphs(c['copy_detail'])
 save+='<h3>'+escape(a['gps_library_only'])+'</h3>'+paragraphs(a['gps_no_embed'])+paragraphs(a['gps_library_note'])
 save+=f'<a class="text-link" href="#verify">{escape(a["gps_verify"])} →</a>'
 versioned('save',a['workspace_start_save_title'],save+more_help(gps.VIDEO))
 verify=paragraphs(c['check_detail'])+paragraphs(a['gps_verify_note'])+paragraphs(a['gps_verify_help'])
 verify+=f'<a class="text-link" href="#undo">{escape(a["gps_undo_history"])} →</a>'
 verify+=f'<p><a class="text-link" href="../{gps.CHECK}">{escape(gps.COPY[locale]["shortcut"])} →</a></p>'
 versioned('verify',a['gps_verify'],verify+more_help(gps.EXPORT)+more_help(gps.PAIR))
 undo='<h3>'+escape(a['gps_undo_batch'])+'</h3>'+paragraphs(c['undo_access'])
 undo+=f'<p><strong>{escape(a["workspace_more"])} → {escape(a["gps_undo_history"])}</strong></p>'
 versioned('undo',a['gps_undo_history'],undo+paragraphs(a['gps_undo_note']))
 def topic(key,body):
  return f'<h3>{escape(a[key])}</h3>'+paragraphs(a[body])
 files='<h3>iPhone / iPad</h3>'+paragraphs(a['help_workspace_files_description_ios'])+'<h3>Mac</h3>'+paragraphs(a['help_workspace_files_description_mac'])
 files+=topic('help_batch_scope_title','help_batch_scope_description')+more_help(gps.LIMIT)+more_help(gps.MAC)
 files+=topic('help_workspace_pending_title','help_workspace_pending_description')
 files+=paragraphs(c['resume_detail'])+topic('next_file_receipts','next_file_receipts_info')
 if locale in sd_import.COPY:
  files = f'<p><a class="text-link" href="../{sd_import.ROUTE}">{escape(sd_import.COPY[locale]["title"])} →</a></p>' + files
 sections.append(('files',c['import_label'],files))
 journeys=paragraphs(c['journeys_intro'])+paragraphs(a['help_journeys_description'])
 postcard=photomap.texts[locale]
 journeys+=f'<h3>{escape(a["journey_share_map"])} · {escape(postcard["diagram"])}</h3>'+paragraphs(a['journey_preview_note'])
 journeys+=f'<h3><a class="text-link" href="../photomap/">{escape(postcard["nav"])} →</a></h3>'+paragraphs(postcard['desc'])
 journeys+=topic('next_trip_clear','next_trip_clear_note')
 sections.append(('journeys',c['journeys_label'],journeys))
 sections.append(('source',c['sources_title'],source_cards(locale)))
 sections.append(('scan',a['help_workspace_scan_title'],paragraphs(a['help_workspace_scan_description'])+paragraphs(a['help_scanner_screenshot_skip_description'])))
 demos=f'<p>{escape(c["demo_links"])} <a href="{root}gpx-migration/" lang="en">English</a> · <a href="{root}zh/gpx-migration/" lang="zh-Hans">简体中文</a></p>'
 sections.append(('gpx',c['gpx_title'],paragraphs(c['gpx_body'])+paragraphs(c['gpx_limits'])+f'<a class="button light" href="{root}samples/pinshot-demo.zip" download>{escape(c["sample"])}</a>'+paragraphs(c['sample_note'])+demos))
 sections.append(('replace',a['workspace_replace_title'],'<h3>iPhone / iPad</h3>'+paragraphs(a['workspace_replace_description_ios'])+'<h3>Mac</h3>'+paragraphs(a['workspace_replace_description_mac'])))
 sections.append(('review',a['help_scanner_edited_media_title'],paragraphs(a['help_scanner_edited_media_description'])))
 sections.append(('time',a['help_scanner_capture_time_title'],paragraphs(a['help_scanner_capture_time_description'])+paragraphs(c['record_body'])))
 sections.append(('formats',a['help_format_support_title'],paragraphs(a['help_format_support_description'])))
 sections.append(('inspect',a['workspace_inspect'],paragraphs(a['media_inspector_entry_description'])+paragraphs(c['plan_legal'])))
 toc=''.join(f'<a href="#{key}">{escape(title)}</a>' for key,title,_ in sections)
 # Keep the old guide's anchor URLs usable without retaining inaccurate text.
 aliases={'choose':['before','match'],'time':['record'],'inspect':['troubleshoot']}
 body=''.join(''.join(f'<span id="{old}" class="anchor-alias"></span>' for old in aliases.get(key,[]))+f'<section id="{key}"><h2>{escape(title)}</h2>{content}</section>' for key,title,content in sections)
 return document_head(locale,'guide/')+header(locale,'guide/')+f'<main id="main" class="guide-page"><div class="wrap"><div class="guide-header"><a class="text-link" href="{relative(locale,root=root)}">{escape(c["home"])}</a><h1>{escape(c["guide"])}</h1><p class="section-lead">{escape(c["guide_intro"])}</p></div><div class="guide-layout"><nav class="guide-toc" aria-label="{escape(c["toc"],quote=True)}"><strong>{escape(c["toc"])}</strong>{toc}</nav><article class="guide-body">{body}</article></div></div></main>'+footer(locale,'guide/')

def discovery_page(locale, route):
 root = root_for(locale,route)
 store = gps.campaign(WEBSITE_STORE,route)
 top = header(locale,route).replace(escape(WEBSITE_STORE),escape(store))
 if route == gps.CHECK:
  c = gps.COPY[locale]
  head = document_head(locale,route,c['title']+' — PinShot',c['intro'])
  content = gps.application(locale,store,icon)
 else:
  c = gps.ARTICLES[route][locale]
  image = 'images/travel-lake.jpg'
  if route == gps.VIDEO:
   image = 'videos/library-gps-zh.jpg' if locale == 'zh-Hans' else 'images/travel-lake.jpg'
  head = document_head(locale,route,c['title']+' — PinShot',c['description'],image)
  content = gps.article(locale,route,root,store,icon)
 return head+top+content+footer(locale,route)

def migration_page(locale):
 legacy='zh' if locale=='zh-Hans' else 'en';c=migration_content.COPY[legacy]
 root=root_for(locale,'gpx-migration/')
 return document_head(locale,'gpx-migration/',c['title'],c['description'])+header(locale,'gpx-migration/')+migration_content.content(legacy,root,WEBSITE_STORE)+footer(locale,'gpx-migration/')

def practice_page(locale, route):
 root = root_for(locale, route)
 lesson = sd_import.COPY[locale] if route == sd_import.ROUTE else field_guides.LESSONS[field_guides.ROUTES[route], locale]
 head = document_head(locale, route, lesson['title'] + ' — PinShot', lesson['description'])
 head = head.replace('</head>', f'<link rel="stylesheet" href="{root}assets/lessons.css"></head>')
 if route == sd_import.ROUTE:
  store = sd_import.destination(WEBSITE_STORE,locale)
  top = header(locale,route).replace(escape(WEBSITE_STORE),escape(store))
  return head + top + sd_import.render(locale,root,store) + footer(locale,route)
 store = field_guides.campaign_page(WEBSITE_STORE, field_guides.ROUTES[route])
 top = header(locale, route).replace(escape(WEBSITE_STORE), escape(store))
 return head + top + field_guides.content(locale, route, root, WEBSITE_STORE) + footer(locale, route)

def rescue_page(locale):
 c = rescue.COPY[locale]
 root = root_for(locale, rescue.ROUTE)
 head = document_head(locale, rescue.ROUTE, c['title'] + ' — PinShot', c['intro'], f'rescue/{locale}.jpg')
 head = head.replace('</head>', f'<link rel="stylesheet" href="{root}assets/rescue.css"></head>')
 top = header(locale, rescue.ROUTE).replace(escape(WEBSITE_STORE), escape(rescue.destination(WEBSITE_STORE, 'main')))
 return head + top + rescue.content(locale, root, WEBSITE_STORE, COPY[locale], APP[locale]) + footer(locale, rescue.ROUTE)

def main():
 assert set(COPY)==set(LOCALES)==set(APP)
 assert all(set(value)==set(COPY['en']) for value in COPY.values())
 pages=[]
 for locale,config in LOCALES.items():
  sections = ['', 'guide/', rescue.ROUTE, gps.CHECK, photomap.ROUTE]
  if locale in gps.LANGUAGES:
   sections.extend([*gps.ROUTES, *field_guides.ROUTES, sd_import.ROUTE, 'gpx-migration/'])
  for section in sections:
   path = config['path'] + section
   if section == photomap.ROUTE:
    t=photomap.texts[locale]
    source=photomap.page(locale, document_head(locale,section,t['title']+' · PinShot',t['desc']),
                         header(locale,section),footer(locale,section),root_for(locale,section),STORE,WEBSITE_STORE,app_name(locale))
   elif section in (gps.CHECK, *gps.ROUTES):
    source = discovery_page(locale, section)
   elif section in field_guides.ROUTES or section == sd_import.ROUTE:
    source = practice_page(locale, section)
   else:
    source = {'':home_page, 'guide/':guide_page, rescue.ROUTE:rescue_page,
              'gpx-migration/':migration_page}[section](locale)
   dest = ROOT/path
   dest.mkdir(parents=True,exist_ok=True)
   (dest/'index.html').write_text(source,encoding='utf-8')
   pages.append((path, modified(locale, section), film(locale, section)))
 for path in ['privacy/','privacy/terms.html']:
  pages.append((path, CONTENT_DATES[path], None))
 write_sitemap(pages)
 print(f'Rendered {len(pages)-2} pages including GPS checks, guides and demos. Preserved 2 legal pages.')

if __name__=='__main__':main()
