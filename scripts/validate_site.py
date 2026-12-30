#!/usr/bin/env python3
"""Check generated pages, language routes, anchors, assets and preserved demo media."""
from datetime import date
from html.parser import HTMLParser
from html import unescape
import json
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote, parse_qs
import xml.etree.ElementTree as ET
from site_copy import COPY, LOCALES
from field_guides import LANGUAGES, ROUTES
import sd_import
import photomap
import rescue
import gps_pages as gps

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = "https://robincoderzhao.github.io/pinshot-legal/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.alternates = {}
        self.language = None
        self.h1 = 0
        self.canonical = None
        self.title = self.description = ''
        self.in_title = False
        self.feed(path.read_text())

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "meta" and attrs.get("name") == "description":
            self.description = attrs.get("content", "")
        if "id" in attrs:
            assert attrs["id"] not in self.ids, (self.path, "duplicate ID", attrs["id"])
            self.ids.add(attrs["id"])
        if tag == "html":
            self.language = attrs.get("lang")
        if tag == "h1":
            self.h1 += 1
        if tag == "link" and attrs.get("rel") == "alternate":
            self.alternates[attrs["hreflang"]] = attrs["href"]
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        for key in ["href", "src", "poster"]:
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag == "option" and attrs.get("value"):
            self.links.append(attrs["value"])


def validate_discovery(pages):
    titles, descriptions = set(), set()
    for lang, config in LOCALES.items():
        prefix = config["path"]
        home = pages[prefix + 'index.html']
        assert gps.CHECK in home.links
        assert '../'+gps.CHECK in pages[prefix+'guide/index.html'].links
        for route in (gps.CHECK, *(gps.ROUTES if lang in gps.LANGUAGES else ())):
            page = pages[prefix + route + 'index.html']
            source = page.path.read_text()
            assert page.language == lang
            assert page.title and page.title not in titles, (lang, route, 'duplicate title')
            assert page.description and page.description not in descriptions
            titles.add(page.title)
            descriptions.add(page.description)
            for dest, href in page.alternates.items():
                expected = PUBLIC + LOCALES['en' if dest == 'x-default' else dest]['path'] + route
                assert href == expected, (lang, route, href)
            schema = json.loads(source.split('<script type="application/ld+json">')[1].split('</script>')[0])
            assert schema['url'] == page.canonical and schema['inLanguage'] == lang
            assert schema['description'] == page.description
            links = [urlsplit(url) for url in page.links if urlsplit(url).netloc == 'apps.apple.com']
            assert len(links) >= 2
            for url in links:
                campaign = 'gpscheck' if route == gps.CHECK else 'gpsguide'
                assert url.path.endswith('id6784540498') and parse_qs(url.query).get('ct') == [campaign]
            if route == gps.CHECK:
                assert schema['@type'] == 'WebApplication' and schema['offers']['price'] == '0'
                assert 'data-gps-check=' in source and "connect-src 'none'" in source and "form-action 'none'" in source
                assert 'name="referrer" content="no-referrer"' in source
                assert 'gps-check.js?v=' in source and (ROOT/'assets/gps-reader.js').is_file()
                for lang_key in ('summary', 'present', 'absent', 'unknown', 'ifMissing', 'ifFound', 'ifUnknown'):
                    assert gps.COPY[lang][lang_key] in unescape(source)
                if lang in gps.LANGUAGES:
                    assert all('../'+r in page.links and r in home.links for r in gps.ROUTES)
            else:
                assert schema['@type'] == 'TechArticle' and '../'+gps.CHECK in page.links
                assert len(gps.ARTICLES[route][lang]['steps']) == 3
                if route == gps.PAIR:
                    assert 'data-pair=' in source and 'example-gps.js?v=' in source
                    assert all(any(link.endswith(f'samples/lake-{sample}.mp4') for link in page.links)
                               for sample in ('A', 'B'))
                if route == gps.LIMIT:
                    assert 'data-allowance=' in source and 'allowance.js?v=' in source
                if route == gps.VIDEO:
                    suffix = 'zh' if lang == 'zh-Hans' else 'en'
                    video = 'assets/videos/library-gps-'+suffix
                    for ext in ('.mp4','.vtt','.jpg'):
                        assert any(link.endswith(video+ext) for link in page.links)
                    assert (ROOT/(video+'.vtt')).read_text().count('-->') == 9
                    assert 'preload="none"' in source and 'autoplay' not in source


def validate_search(pages, sitemap):
    entries = {}
    titles = set()
    videos = set()
    for row in sitemap.getroot():
        url = row.findtext('{*}loc')
        assert url.startswith(PUBLIC) and url not in entries, url
        entries[url] = row
        date.fromisoformat(row.findtext('{*}lastmod'))
    for path, page in pages.items():
        if path.startswith('privacy/'):
            continue
        row = entries[page.canonical]
        source = (ROOT / path).read_text()
        assert page.title and page.title not in titles and page.description, path
        titles.add(page.title)
        schema = json.loads(source.split('<script type="application/ld+json">')[1].split('</script>')[0])
        assert schema['url'] == page.canonical and schema['inLanguage'] == page.language, path
        assert source.count('assets/lesson-source.js?v=') == 1, path
        if schema['@type'] == 'SoftwareApplication':
            assert schema['identifier'] == '6784540498' and schema['name'] in unescape(source)
        if schema['@type'] == 'TechArticle':
            assert schema['dateModified'] == row.findtext('{*}lastmod'), path
        if path in ('guide/index.html', 'zh/guide/index.html'):
            assert all('../' + route in page.links for route in gps.ROUTES), path
        entry = row.find('{*}video')
        assert (entry is not None) == ('video' in schema) == ('<video ' in source), path
        if entry is None:
            continue
        video = schema['video']
        assert video['@type'] == 'VideoObject' and video['inLanguage'] == page.language
        assert video['transcript'] and 'class="film-steps"' in source, path
        links = {urljoin(page.canonical, link) for link in page.links}
        for tag, field in [('content_loc','contentUrl'), ('thumbnail_loc','thumbnailUrl'), ('title','name'),
                           ('publication_date','uploadDate'), ('description','description')]:
            assert entry.findtext('{*}' + tag) == video[field], path
        assert video['contentUrl'] in links and video['thumbnailUrl'] in links, path
        assert video['contentUrl'].removesuffix('.mp4') + '.vtt' in links, path
        assert video['contentUrl'] not in videos, path
        videos.add(video['contentUrl'])
    print(f'Checked {len(titles)} localized titles and {len(videos)} video entries against their pages.')


def main():
    expected = set()
    for language, config in LOCALES.items():
        for section in ["", "guide/", rescue.ROUTE, gps.CHECK, photomap.ROUTE]:
            expected.add(config["path"] + section + "index.html")
    expected |= {"gpx-migration/index.html", "zh/gpx-migration/index.html", "privacy/index.html", "privacy/terms.html"}
    practice = {LOCALES[lang]["path"] + route + "index.html" for lang in LANGUAGES for route in (*ROUTES, sd_import.ROUTE)}
    questions = {LOCALES[lang]["path"] + route + "index.html" for lang in gps.LANGUAGES for route in gps.ROUTES}
    expected.update(practice | questions)
    for lang, data in sd_import.COPY.items():
        article = (ROOT / LOCALES[lang]['path'] / sd_import.ROUTE / "index.html").read_text()
        assert data['title'] in unescape(article)
        assert 'card21-web-' in article and 'id6784540498' in article
        assert 'kind="captions"' in article and '<video controls playsinline' in article
        assert 'href="../sd-card-import/"' in (ROOT / LOCALES[lang]['path'] / 'guide/index.html').read_text()
    pages = {path: Page(ROOT / path) for path in sorted(expected)}
    assert set(COPY) == set(LOCALES)
    assert all(set(copy) == set(COPY["en"]) for copy in COPY.values())
    app = json.loads((ROOT / "scripts/app_guide_copy.json").read_text())["languages"]
    assert set(app) == set(LOCALES)
    assert all(set(copy) == set(app["en"]) for copy in app.values())
    for lang, config in LOCALES.items():
        prefix = config["path"]
        home = pages[prefix + "index.html"]
        recovery = pages[prefix + rescue.ROUTE + "index.html"]
        assert rescue.ROUTE in home.links and recovery.language == lang
        for suffix in ('.mp4', '-poster.jpg', '.vtt'):
            assert any(href.endswith(f'assets/rescue/{lang}{suffix}') for href in recovery.links)
        campaigns = {parse_qs(urlsplit(url).query)['ct'][0] for url in recovery.links
                     if url.startswith('https://apps.apple.com/')}
        assert campaigns == {'rescue22-photo', 'rescue22-track', 'rescue22-main'}, lang
        guide = pages[prefix + "guide/index.html"]
        assert home.language == guide.language == lang, lang
        assert photomap.ROUTE in home.links and '../'+photomap.ROUTE in guide.links
        postcard=(ROOT/prefix/photomap.ROUTE/'index.html').read_text()
        assert 'data-template' in postcard and "connect-src 'none'" in postcard and 'data-copy' in postcard and 'data-name' in postcard
        assert all(f'data-style="{key}"' in postcard for key in ['paper','night','road','relief'])
        assert {"release-1-6", "release-1-5"}.issubset(home.ids), lang
        assert {"guide/#files", "guide/#journeys", "guide/#place", "guide/#pair",
                "guide/#save", "guide/#verify"}.issubset(home.links), lang
        assert "../guide/#place" in recovery.links, lang
        assert {"place", "pair", "diagnose", "save", "verify", "undo"}.issubset(guide.ids), lang
        assert {"files", "journeys", "choose", "scan", "replace", "gpx"}.issubset(guide.ids), lang
        text = unescape((ROOT / prefix / "guide/index.html").read_text())
        assert COPY[lang]["prerequisite"] in text, lang
        for key in ("help_place_info", "help_pair_info", "gps_library_note", "gps_no_embed",
                    "gps_verify_note", "gps_verify_help", "gps_undo_note", "gps_undo_batch",
                    "help_workspace_files_description_ios", "help_workspace_files_description_mac",
                    "help_batch_scope_description", "help_workspace_pending_description",
                    "help_journeys_description", "journey_preview_note", "next_trip_clear_note"):
            assert all(part in text for part in app[lang][key].split("\n\n")), (lang, key)
        for page, disclosures in [("index.html", ("place-clock", "location-records", "local-import", "journey-preview")),
                                  ("terms.html", ("media-saving", "location-limits", "smart-import", "journeys"))]:
            source = (ROOT / "privacy" / page).read_text()
            section = source.split(f'id="content-{lang}"', 1)[1].split('<div id="content-', 1)[0]
            assert app[lang]["workspace_start_save_detail"] in unescape(section), (lang, page)
            for key in ("release-1.5.0", "release-1.6.0", "photomap", *disclosures):
                assert section.count(f'data-disclosure="{key}"') == 1, (lang, page, key)
            if page == "index.html":
                assert section.count('data-disclosure="photomap-link"') == 1, lang
                assert app[lang]["journey_preview_note"] in unescape(section), lang
    validate_discovery(pages)
    checked = 0
    for path, page in pages.items():
        assert page.h1 == 1, (path, "one main heading required")
        assert page.language in LOCALES, (path, page.language)
        if not path.startswith("privacy/"):
            canonical_path = path.removesuffix("index.html")
            assert page.canonical == PUBLIC + canonical_path, (path, page.canonical)
            languages = {"en", "zh-Hans"} if "gpx-migration" in path or path in practice or path in questions else set(LOCALES)
            assert set(page.alternates) == languages | {"x-default"}, path
        for link in page.links:
            url = urlsplit(urljoin(PUBLIC + path, link))
            if url.scheme not in {"http", "https"} or url.netloc != urlsplit(PUBLIC).netloc:
                continue
            assert url.path.startswith("/pinshot-legal/"), (path, "escapes site prefix", link)
            relative = unquote(url.path[len("/pinshot-legal/"):])
            target = ROOT / relative
            if target.is_dir():
                target /= "index.html"
            assert target.is_file(), (path, "missing target", link)
            key = target.relative_to(ROOT).as_posix()
            if url.fragment and target.suffix == ".html":
                assert key in pages and unquote(url.fragment) in pages[key].ids, (path, "missing anchor", link)
            query = parse_qs(url.query)
            if "lang" in query:
                assert key.startswith("privacy/") and query["lang"][0] in LOCALES, (path, link)
            checked += 1
    for language in ["en", "zh"]:
        for extension in [".mp4", ".poster.jpg", ".vtt", ".srt"]:
            assert (ROOT / f"assets/videos/pinshot-gpx-demo-{language}{extension}").is_file()
    sitemap = ET.parse(ROOT / "sitemap.xml")
    sitemap_urls = {node.text for node in sitemap.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
    expected_urls = {PUBLIC + path.removesuffix("index.html") for path in expected}
    assert sitemap_urls == expected_urls
    plain = (ROOT / 'sitemap.txt').read_text(encoding='utf-8').splitlines()
    assert len(plain) == len(expected_urls) and set(plain) == expected_urls
    assert all(url.startswith(PUBLIC) and url.isascii() and not urlsplit(url).query for url in plain)
    for lang, config in LOCALES.items():
        home = pages[config['path'] + 'index.html']
        assert COPY[lang]['allowance_note'] in unescape(home.path.read_text())
        if lang in gps.LANGUAGES:
            assert '../' + gps.MAC in pages[config['path'] + gps.LIMIT + 'index.html'].links
    validate_search(pages, sitemap)
    for path in expected:
        if path.startswith("privacy/"):
            continue
        content = (ROOT / path).read_text()
        assert "app-tag-en.jpg" not in content and "app-tag-zh.jpg" not in content, path
        for stale in ["A matching recording is essential", "尚不支持通用 GPX", "Mac Photos uses validated replacement"]:
            assert stale not in content, (path, stale)
    print(f"Validated {len(pages)} pages and {checked} local links/assets, six language routes and both GPX demos.")


if __name__ == "__main__":
    main()
