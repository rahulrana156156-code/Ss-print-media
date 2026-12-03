import glob
import os
import re

exclude = {
    'index_cleaned.html', 'nav_all_12_categories.html', 'nav_markup.html',
    'nav_markup_complete.html', 'nav_perfect_12.html', 'vistaprint_mirror.html', 'vistaprint_raw.html'
}
live_root = [f for f in sorted(glob.glob('*.html')) if f not in exclude]
prod_files = sorted(glob.glob('products/*.html'))
all_files = live_root + prod_files

bad_js = 0
bad_ext = 0
missing_target = 0
bad_img = 0
missing_js = 0
vp_heading = 0

broken_samples = []

for fn in all_files:
    with open(fn, 'r', encoding='utf-8') as f:
        html = f.read()
    base = os.path.dirname(fn)

    for h in re.findall(r'href="([^"]*)"', html):
        if not h or h == '#' or h.startswith('javascript:'):
            bad_js += 1
            if len(broken_samples) < 10:
                broken_samples.append((fn, 'bad_js', h))
        elif h.startswith(('http://', 'https://')):
            if 'wa.me/919873483250' not in h and 'cms.cloudinary.vpsvc.com' not in h:
                bad_ext += 1
                if len(broken_samples) < 10:
                    broken_samples.append((fn, 'bad_ext', h))
        elif not h.startswith(('tel:', '#')):
            t = os.path.normpath(os.path.join(base, h.split('#')[0].split('?')[0]))
            if not os.path.exists(t):
                missing_target += 1
                if len(broken_samples) < 10:
                    broken_samples.append((fn, 'missing_target', h))

    if 'Flyout' in html:
        bad_img += 1
    if 'interactive.js?v=6' not in html and 'interactive.js' not in html:
        missing_js += 1
    if re.search(r'heading="[^"]*(?:vista|cimpress)[^"]*"', html, re.I):
        vp_heading += 1

print(f'Audited {len(live_root)} root + {len(prod_files)} product = {len(all_files)} total pages:')
print(f'  bad_js={bad_js}')
print(f'  bad_ext={bad_ext}')
print(f'  missing_target={missing_target}')
print(f'  bad_flyout_img={bad_img}')
print(f'  missing_js={missing_js}')
print(f'  vp_heading_attr={vp_heading}')
if broken_samples:
    print('  SAMPLES:', broken_samples)
