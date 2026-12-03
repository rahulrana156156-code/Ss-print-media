from bs4 import BeautifulSoup
import json
import re

files = [
    'index.html', 'offers.html', 'business-cards.html', 'calendars-notebooks-and-diaries.html',
    'stationery.html', 'stamps.html', 'signs-posters.html', 'packaging-materials.html',
    'clothing-bags.html', 'photo-gifts.html', 'pens.html'
]

products = {}
footer_links = {}

def slugify(text):
    s = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')
    return s[:70] if s else 'product'

for fn in files:
    with open(fn, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # 1. Scan product tiles
    tiles = soup.find_all(class_=lambda c: c and ('standard-tile' in c or 'product-tile' in c))
    for tile in tiles:
        # Check if inside Explore all categories (those are categories, keep category link, or check)
        sec = tile.find_parent(['section', 'div'])
        # Get title
        h = tile.find(['h3', 'h4', 'p']) or tile.find(class_=lambda c: c and ('header' in c.lower() or 'title' in c.lower()))
        title = ''
        if tile.find(class_='swan-standard-tile-header'):
            title = tile.find(class_='swan-standard-tile-header').get_text(' ', strip=True)
        elif h:
            title = h.get_text(' ', strip=True)
        if not title or len(title) < 2:
            # try link text
            a = tile.find('a')
            if a:
                title = a.get_text(' ', strip=True)
        if not title or len(title) < 2:
            continue

        # Clean rating/review noise from title if concatenated
        title_clean = re.sub(r'\s*\d\.\d\s*\(\d+\).*$', '', title).strip()
        title_clean = re.sub(r'\s*(New options|New|Best Seller|SPECIAL OFFER)\s*$', '', title_clean, flags=re.I).strip()
        if not title_clean or len(title_clean) < 2:
            continue

        # Get image
        img_el = tile.find('img')
        img_src = ''
        if img_el:
            src = img_el.get('src', '') or img_el.get('data-src', '')
            if src and not src.startswith('data:'):
                img_src = src

        # Get price
        price_el = tile.find(class_='ep-pricing-module-price-cHJpY') or tile.find(class_='swan-standard-tile-price')
        price = price_el.get_text(' ', strip=True) if price_el else ''
        if not price:
            callout = tile.find(string=re.compile(r'BUY\s+\d+|From\s+₹|Starting\s+at\s+₹|₹', re.I))
            if callout:
                price = str(callout).strip()

        unit_el = tile.find(class_='ep-pricing-module-price-with-quantity-cHJpY')
        unit = unit_el.get_text(' ', strip=True) if unit_el else ''

        slug = slugify(title_clean)
        if slug not in products:
            products[slug] = {
                'slug': slug,
                'title': title_clean,
                'image': img_src,
                'price': price,
                'unit': unit,
                'source_pages': [fn],
                'category_page': fn if fn != 'index.html' and fn != 'offers.html' else ''
            }
        else:
            if not products[slug]['image'] and img_src:
                products[slug]['image'] = img_src
            if not products[slug]['price'] and price:
                products[slug]['price'] = price
            if not products[slug]['unit'] and unit:
                products[slug]['unit'] = unit
            if fn not in products[slug]['source_pages']:
                products[slug]['source_pages'].append(fn)
            if not products[slug]['category_page'] and fn not in ['index.html', 'offers.html']:
                products[slug]['category_page'] = fn

    # 2. Also scan mega-menu product sublinks!
    nav = soup.find('nav', attrs={'aria-label': 'Main navigation'})
    if nav:
        for sub_ul in nav.find_all('ul', class_=lambda c: c and 'DesktopNavigationItem_desktop-nav-container' in str(c)):
            for a in sub_ul.find_all('a'):
                txt = a.get_text(' ', strip=True)
                txt = re.sub(r'\s*New\s*$', '', txt, flags=re.I).strip()
                if not txt or txt.startswith('See All') or txt.startswith('Shop all') or len(txt) < 3:
                    continue
                slug = slugify(txt)
                href = a.get('href', '')
                cat_pg = href if href.endswith('.html') else ''
                if slug not in products:
                    products[slug] = {
                        'slug': slug,
                        'title': txt,
                        'image': '',
                        'price': '',
                        'unit': '',
                        'source_pages': ['megamenu'],
                        'category_page': cat_pg
                    }

    # 3. Footer links
    footer = soup.find('footer')
    if footer:
        for a in footer.find_all('a'):
            txt = (a.get_text(' ', strip=True) or a.get('aria-label', '')).strip()
            href = a.get('href', '')
            if txt:
                footer_links[txt] = href

no_img = [p for p in products.values() if not p['image']]
no_price = [p for p in products.values() if not p['price']]
print(f'Total unique products discovered: {len(products)}')
print(f'Products with images: {len(products) - len(no_img)} | Without images: {len(no_img)}')
print(f'Products with prices: {len(products) - len(no_price)} | Without prices: {len(no_price)}')
print('\nSample products without images:')
for p in no_img[:20]:
    print(' ', p['title'], '->', p['category_page'])

print('\nAll unique footer links:')
for k, v in sorted(footer_links.items()):
    print(f'  {k:45s} -> {v}')

with open('catalog_audit.json', 'w', encoding='utf-8') as f:
    json.dump({'products': products, 'footer_links': footer_links}, f, indent=2)
