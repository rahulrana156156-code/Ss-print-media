import glob

exclude = {
    'index_cleaned.html', 'nav_all_12_categories.html', 'nav_markup.html',
    'nav_markup_complete.html', 'nav_perfect_12.html', 'vistaprint_mirror.html', 'vistaprint_raw.html'
}
root_files = [f for f in sorted(glob.glob('*.html')) if f not in exclude]
prod_files = sorted(glob.glob('products/*.html'))

for fn in root_files:
    with open(fn, 'r', encoding='utf-8') as f:
        s = f.read()
    if 'ss-responsive.css' not in s and '</head>' in s:
        s = s.replace('</head>', '<link id="ss-responsive-css" rel="stylesheet" href="assets/css/ss-responsive.css?v=2"/></head>', 1)
    s = s.replace('ss-responsive.css?v=2', 'ss-responsive.css?v=3')
    s = s.replace('assets/js/interactive.js?v=7', 'assets/js/interactive.js?v=8')
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(s)

for fn in prod_files:
    with open(fn, 'r', encoding='utf-8') as f:
        s = f.read()
    if 'ss-responsive.css' not in s and '</head>' in s:
        s = s.replace('</head>', '<link id="ss-responsive-css" rel="stylesheet" href="../assets/css/ss-responsive.css?v=2"/></head>', 1)
    s = s.replace('ss-responsive.css?v=2', 'ss-responsive.css?v=3')
    s = s.replace('../assets/js/interactive.js?v=7', '../assets/js/interactive.js?v=8')
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(s)

print(f'Updated {len(root_files)} root + {len(prod_files)} product pages with ss-responsive.css & interactive.js?v=7!')
