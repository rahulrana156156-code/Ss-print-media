import os
import re
import hashlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

os.makedirs('assets/css', exist_ok=True)
os.makedirs('assets/fonts', exist_ok=True)
os.makedirs('assets/icons', exist_ok=True)

files = [
    'index.html', 'business-cards.html', 'calendars-notebooks-and-diaries.html',
    'stationery.html', 'stamps.html', 'signs-posters.html', 'packaging-materials.html',
    'clothing-bags.html', 'photo-gifts.html', 'pens.html'
]

css_urls = set()
font_urls = set()
svg_urls = set()

for fn in files:
    with open(fn, 'r', encoding='utf-8') as f:
        html = f.read()
    for u in re.findall(r'https?://(?:www\.)?vistaprint\.in[^\s"\'<>)]+', html):
        if '.css' in u:
            css_urls.add(u)
        elif '.woff' in u:
            font_urls.add(u)
        elif '.svg' in u:
            svg_urls.add(u)

print(f'Found {len(css_urls)} CSS, {len(font_urls)} fonts, {len(svg_urls)} SVGs')

def download_file(args):
    url, folder = args
    base = url.split('/')[-1].split('?')[0]
    base = re.sub(r'[^a-zA-Z0-9._-]', '_', base)
    if base == 'vistaprint.css':
        base = 'ss-theme.css'
    elif 'vistaprint' in base.lower():
        base = re.sub(r'vistaprint', 'ss-theme', base, flags=re.I)
    local_path = f'{folder}/{base}'
    if not os.path.exists(local_path):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=15) as r:
                data = r.read()
            with open(local_path, 'wb') as out:
                out.write(data)
        except Exception as e:
            print(f'Failed {url}: {e}')
            return url, url
    return url, local_path

tasks = [(u, 'assets/css') for u in css_urls] + \
        [(u, 'assets/fonts') for u in font_urls] + \
        [(u, 'assets/icons') for u in svg_urls]

with ThreadPoolExecutor(max_workers=10) as ex:
    results = dict(ex.map(download_file, tasks))

# Rewrite any relative url(...) inside downloaded CSS files if needed
for local_css in set(results.values()):
    if local_css.endswith('.css') and os.path.exists(local_css):
        with open(local_css, 'r', encoding='utf-8', errors='ignore') as f:
            css_text = f.read()
        # Replace any hardcoded vistaprint.in font/icon references inside CSS
        changed = False
        for remote, local in results.items():
            if remote in css_text:
                css_text = css_text.replace(remote, '../../' + local)
                changed = True
        if changed:
            with open(local_css, 'w', encoding='utf-8') as f:
                f.write(css_text)

import json
with open('asset_map.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2)

print('Successfully localized', len(results), 'assets into assets/css, assets/fonts, assets/icons!')
