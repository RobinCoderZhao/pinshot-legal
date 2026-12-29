"""Public search metadata for the static site. No user files or third-party scripts."""
from datetime import date
from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = 'https://robincoderzhao.github.io/pinshot-legal/'
# Publication date of each original local video, rounded duration in seconds and poster suffix.
VIDEOS = {
    'missing-location/': ('assets/rescue/{}', '2026-12-22', 16, '-poster.jpg'),
    'sd-card-import/': ('assets/videos/sd-import-{}', '2026-12-21', 16, '.jpg'),
    'video-gps-iphone/': ('assets/videos/library-gps-{}', '2026-12-24', 30, '.jpg'),
    'gpx-migration/': ('assets/videos/pinshot-gpx-demo-{}', '2026-11-12', 56, '.poster.jpg'),
}
TRANSCRIPT = {'en': 'Read the video steps', 'zh-Hans': '查看视频文字步骤', 'zh-Hant': '查看影片文字步驟',
              'ja': '動画の手順をテキストで読む', 'es': 'Leer los pasos del vídeo', 'fr': 'Lire les étapes de la vidéo'}


def video_path(route, locale):
    pattern = VIDEOS[route][0]
    suffix = 'zh' if locale == 'zh-Hans' and route != 'missing-location/' else locale
    return pattern.format(suffix)


def cues(stem):
    """Read our plain WebVTT cues with or without sequence numbers and hours."""
    for block in (ROOT / (stem + '.vtt')).read_text(encoding='utf-8').strip().split('\n\n'):
        lines = block.splitlines()
        for i, line in enumerate(lines):
            if '-->' in line:
                start = line.split('.')[0][-5:]
                yield start, lines[i+1:]
                break


def transcript(route, locale):
    steps = ''.join(f'<li><span>{start}</span><div>{"<br>".join(map(escape, lines))}</div></li>'
                    for start, lines in cues(video_path(route, locale)))
    return (f'<details class="film-steps"><summary>{TRANSCRIPT[locale]}</summary>'
            f'<ol>{steps}</ol></details>')


def video_data(route, locale, name):
    stem = video_path(route, locale)
    _, published, duration, poster = VIDEOS[route]
    joiner = '' if locale in ('zh-Hans', 'zh-Hant', 'ja') else ' '
    lines = [joiner.join(parts) for _, parts in cues(stem)]
    return {'@type': 'VideoObject', 'name': name, 'inLanguage': locale,
            'description': joiner.join(lines[:3]), 'transcript': '\n'.join(lines),
            'uploadDate': published, 'duration': f'PT{duration}S',
            'thumbnailUrl': PUBLIC + stem + poster, 'contentUrl': PUBLIC + stem + '.mp4'}


def write_sitemap(pages):
    root = ET.Element('urlset', {'xmlns': 'http://www.sitemaps.org/schemas/sitemap/0.9',
                                 'xmlns:video': 'http://www.google.com/schemas/sitemap-video/1.1'})
    for path, modified, video in pages:
        url = ET.SubElement(root, 'url')
        ET.SubElement(url, 'loc').text = PUBLIC + path
        ET.SubElement(url, 'lastmod').text = date.fromisoformat(modified).isoformat()
        if video:
            entry = ET.SubElement(url, 'video:video')
            for tag, field in [('thumbnail_loc', 'thumbnailUrl'), ('title', 'name'),
                               ('description', 'description'), ('content_loc', 'contentUrl'),
                               ('publication_date', 'uploadDate')]:
                ET.SubElement(entry, 'video:' + tag).text = video[field]
    # A plain URL list gives search engines a second read path without
    # duplicating URL selection or losing videos from the main XML feed.
    (ROOT / 'sitemap.txt').write_text(''.join(row.findtext('loc') + '\n' for row in root), encoding='utf-8')
    ET.indent(root)
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n' +
                                     ET.tostring(root, encoding='unicode') + '\n', encoding='utf-8')
