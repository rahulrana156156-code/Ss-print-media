import re

files = [
    'index.html', 'business-cards.html', 'calendars-notebooks-and-diaries.html',
    'stationery.html', 'stamps.html', 'signs-posters.html', 'packaging-materials.html',
    'clothing-bags.html', 'photo-gifts.html', 'pens.html'
]

vp_urls = set()
for fn in files:
    with open(fn, 'r', encoding='utf-8') as f:
        html = f.read()
    for m in re.findall(r'https?://[^\s"\'<>)]+', html):
        if 'vistaprint' in m.lower() or 'cimpress' in m.lower():
            vp_urls.add(m)

css_urls = [u for u in vp_urls if '.css' in u]
font_urls = [u for u in vp_urls if '.woff' in u]
svg_urls = [u for u in vp_urls if '.svg' in u]
other_urls = [u for u in vp_urls if u not in css_urls and u not in font_urls and u not in svg_urls]

print(f'CSS: {len(css_urls)}, Fonts: {len(font_urls)}, SVGs: {len(svg_urls)}, Others: {len(other_urls)}')
for u in sorted(other_urls):
    print('  OTHER:', u)
for u in sorted(svg_urls):
    print('  SVG:', u)
