#!/usr/bin/env python3
"""Notify Bing/IndexNow of published PinShot URLs. Prints a preview unless --send is given."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
import re
import subprocess
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

from search_assets import PUBLIC, ROOT

ENDPOINT = 'https://api.indexnow.org/indexnow'


def urls_from(data):
    urls = [row.findtext('{*}loc') for row in ET.fromstring(data)]
    if not urls or len(set(urls)) != len(urls):
        raise ValueError('Missing or duplicate sitemap URLs')
    for url in urls:
        if not url or not url.startswith(PUBLIC) or not re.fullmatch(r'(?:[a-z0-9-]+/)*(?:terms\.html)?', url[len(PUBLIC):]):
            raise ValueError(f'Unexpected public path {url}')
    return urls


def page_path(url):
    return url[len(PUBLIC):] + ('index.html' if url.endswith('/') else '')


def check_live(path):
    # Check ordinary canonical URLs, including the base path, without redirects or cache busters.
    public = PUBLIC + path.removesuffix('index.html')
    expected = (ROOT / path).read_bytes()
    # Retry a slow public GET once, never resend a notification automatically.
    for _ in range(2):
        result = subprocess.run(['curl', '-sS', '--compressed', '--max-time', '45', '-w',
                                 '%{http_code}', public], stdout=subprocess.PIPE)
        if result.returncode == 0 and result.stdout[-3:] == b'200' and result.stdout[:-3] == expected:
            return
    raise SystemExit('Could not confirm the deployed content, nothing submitted: ' + public)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--all', action='store_true', help='One-time initial submission')
    mode.add_argument('--since', help='Previously published Git commit')
    parser.add_argument('--send', action='store_true', help='Verify deployment and send one batch')
    args = parser.parse_args()
    urls = urls_from((ROOT / 'sitemap.xml').read_bytes())
    if args.since:
        old = subprocess.check_output(['git', 'rev-parse', '--verify', '--end-of-options',
                                       args.since+'^{commit}'], cwd=ROOT, text=True).strip()
        changed = set(subprocess.check_output(['git', 'diff', '--name-only', old, 'HEAD', '--'],
                                               cwd=ROOT, text=True).splitlines())
        urls = [url for url in urls if page_path(url) in changed]
    print(json.dumps({'endpoint': ENDPOINT, 'count': len(urls), 'urls': urls}, indent=2), flush=True)
    if not args.send or not urls:
        return
    marker, = [p for p in ROOT.glob('*.txt') if re.fullmatch(r'[a-f0-9]{32}', p.stem)]
    if marker.read_text() != marker.stem:
        raise SystemExit('Invalid IndexNow verification file')
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(check_live, [marker.name, 'sitemap.xml', *map(page_path, urls)]))
    payload = {'host': urlsplit(PUBLIC).hostname, 'key': marker.stem, 'keyLocation': PUBLIC + marker.name,
               'urlList': urls}
    response = subprocess.run(['curl', '-sS', '--max-time', '60', '-H', 'Content-Type: application/json; charset=utf-8',
                               '--data-binary', '@-', '-w', '\n%{http_code}', ENDPOINT],
                              input=json.dumps(payload), capture_output=True, text=True, check=True)
    body, _, status = response.stdout.rpartition('\n')
    print(datetime.now().astimezone().isoformat(timespec='seconds'), 'HTTP', status, body[:320])
    if status not in ('200', '202'):
        raise SystemExit('No receipt. Check the response before retrying.')
    print('Received, key verification pending.' if status == '202' else 'Received.', 'Indexing is not guaranteed.')


if __name__ == '__main__':
    main()
