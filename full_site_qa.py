import glob
import os
import re
from bs4 import BeautifulSoup

root_files = sorted(glob.glob('*.html'))
# exclude raw/wip files not part of live site
exclude = {'index_cleaned.html', 'nav_all_12_categories.html', 'nav_markup.html', 'nav_markup_complete.html', 'nav_perfect_12.html', 'vistaprint_mirror.html', 'vistaprint_raw.html'}
live_root = [f for f in root_files if f not in exclude]
prod_files = sorted(glob.glob('products/*.html'))
all_files = live_root + prod_files

print(f'Auditing {len(live_root)} root pages + {len(prod_files)} product pages = {len(all_files)} total pages...')

broken_links = []
bad_imgs = []
unique_buttons = {}
unique_role_buttons = {}
non_local_hrefs = set()
vista_visible = []
missing_scripts = []

for fn in all_files:
    with open(fn, 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    base_dir = os.path.dirname(fn)

    # Check interactive.js present
    if not soup.find('script', src=re.compile(r'interactive\.js')):
        missing_scripts.append(fn)

    # Check visible vistaprint/cimpress
    for node in soup.find_all(string=True):
        if node.parent and node.parent.name in ['script', 'style']:
            continue
        if re.search(r'vista|cimpress', str(node), re.I):
            vista_visible.append((fn, node.parent.name, str(node).strip()[:60]))

    # Check every <a>
    for a in soup.find_all('a'):
        h = a.get('href', '')
        if not h or h == '#' or h.startswith('javascript:'):
            broken_links.append((fn, h, a.get_text(' ', strip=True)[:35]))
            continue
        if h.startswith('tel:') or 'wa.me/919873483250' in h or h == '#maincontentstart':
            continue
        if h.startswith('http'):
            non_local_hrefs.add((fn, h))
            continue
        target = os.path.normpath(os.path.join(base_dir, h.split('#')[0]))
        if not os.path.exists(target):
            broken_links.append((fn, h, a.get_text(' ', strip=True)[:35]))

    # Check every <img>
    for im in soup.find_all('img'):
        src = im.get('src', '')
        if not src:
            bad_imgs.append((fn, 'EMPTY', im.get('alt', '')))
        elif src.startswith('data:'):
            continue
        elif src.startswith(('assets/', '../assets/')):
            clean_p = os.path.normpath(os.path.join(base_dir, src.split('?')[0]))
            if not os.path.exists(clean_p):
                bad_imgs.append((fn, src, im.get('alt', '')))
        elif 'Flyout' in src:
            bad_imgs.append((fn, 'OLD_FLYOUT:' + src, im.get('alt', '')))

    # Catalog every <button>
    for b in soup.find_all('button'):
        bid = b.get('id', '')
        aria = b.get('aria-label', '')
        txt = b.get_text(' ', strip=True)[:40]
        cls = ' '.join(b.get('class', []))[:50]
        key = (bid, aria, txt, cls)
        if key not in unique_buttons:
            unique_buttons[key] = fn

    # Catalog role="tab" or role="button" (non-<a>, non-<button>)
    for el in soup.find_all(attrs={'role': ['tab', 'button']}):
        if el.name in ['a', 'button']:
            continue
        key = (el.name, el.get('role'), el.get_text(' ', strip=True)[:40], ' '.join(el.get('class', []))[:45])
        if key not in unique_role_buttons:
            unique_role_buttons[key] = fn

print('--- AUDIT SUMMARY ---')
print('Missing interactive.js pages:', len(missing_scripts))
print('Visible VistaPrint/Cimpress hits:', len(vista_visible))
if vista_visible:
    print('  Sample:', vista_visible[:5])
print('Broken/empty/dead links:', len(broken_links))
if broken_links:
    print('  Sample:', broken_links[:10])
print('Non-local external hrefs:', len(non_local_hrefs))
if non_local_hrefs:
    print('  Sample:', list(non_local_hrefs)[:10])
print('Bad/missing local images:', len(bad_imgs))
if bad_imgs:
    print('  Sample:', bad_imgs[:10])

print(f'\nUnique <button> patterns across all {len(all_files)} pages: {len(unique_buttons)}')
for (bid, aria, txt, cls), sample_fn in sorted(unique_buttons.items()):
    # collapse slide 1..14 into generic check
    if 'Go to slide' in aria:
        continue
    print(f'  BTN [{sample_fn:28s}] id={bid!r} | aria={aria!r} | text={txt!r} | class={cls!r}')

print(f'\nUnique role=tab/button elements: {len(unique_role_buttons)}')
for k, sample_fn in sorted(unique_role_buttons.items()):
    print(f'  ROLE [{sample_fn:28s}] {k}')
