from bs4 import BeautifulSoup
import json
import re

files = [
    'index.html', 'offers.html', 'business-cards.html', 'calendars-notebooks-and-diaries.html',
    'stationery.html', 'stamps.html', 'signs-posters.html', 'packaging-materials.html',
    'clothing-bags.html', 'photo-gifts.html', 'pens.html'
]

products = {}

def slugify(text):
    s = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')
    return s[:70] if s else 'product'

for fn in files:
    with open(fn, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # Find actual product card containers
    # 1. Exact .swan-standard-tile
    # 2. Index product tiles (a or div inside carousel tracks)
    cards = soup.find_all(class_='swan-standard-tile')
    # Also on index.html, check carousel items
    if fn == 'index.html':
        for img in soup.find_all('img'):
            parent_tile = img.find_parent('a') or img.find_parent('div', class_=lambda c: c and ('tile' in str(c).lower() or 'slide' in str(c).lower()))
            if parent_tile and parent_tile not in cards:
                # ignore header/footer/trust/hero
                if parent_tile.find_parent('header') or parent_tile.find_parent('footer'):
                    continue
                cards.append(parent_tile)

    for tile in cards:
        if tile.find_parent('header') or tile.find_parent('footer'):
            continue

        # Extract title
        title = ''
        h = tile.find(class_='swan-standard-tile-name') or tile.find(class_='swan-standard-tile-header') or tile.find(['h3', 'h4'])
        if h:
            title = h.get_text(' ', strip=True)
        else:
            # check strong/p/span
            for el in tile.find_all(['p', 'span', 'div']):
                t = el.get_text(' ', strip=True)
                if t and 3 <= len(t) <= 65 and not re.search(r'BUY\s+\d+|From\s+₹|Starting|₹|^\d\.\d|^\(\d+\)$|New|Best Seller|SPECIAL OFFER', t, re.I):
                    title = t
                    break
        if not title:
            continue

        title_clean = re.sub(r'\s*\d\.\d\s*\(\d+\).*$', '', title).strip()
        title_clean = re.sub(r'\s*(New options|New|Best Seller|SPECIAL OFFER)\s*$', '', title_clean, flags=re.I).strip()
        if not title_clean or len(title_clean) < 3 or 'explore' in title_clean.lower() and len(title_clean) > 40:
            continue

        # Image
        img_src = ''
        for im in tile.find_all('img'):
            s = im.get('src', '') or im.get('data-src', '')
            if s and not s.startswith('data:') and 'swan-icon' not in ' '.join(im.get('class', [])):
                img_src = s
                break

        # Price
        price = ''
        p_el = tile.find(class_='ep-pricing-module-price-cHJpY') or tile.find(class_='swan-standard-tile-price')
        if p_el:
            price = p_el.get_text(' ', strip=True)
        else:
            callout = tile.find(string=re.compile(r'BUY\s+\d+\s*@\s*₹|From\s+₹|Starting\s+at\s+₹|₹\s*\d+', re.I))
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
                'category_page': fn if fn not in ['index.html', 'offers.html'] else ''
            }
        else:
            if not products[slug]['image'] and img_src:
                products[slug]['image'] = img_src
            if not products[slug]['price'] and price:
                products[slug]['price'] = price
            if not products[slug]['unit'] and unit:
                products[slug]['unit'] = unit
            if not products[slug]['category_page'] and fn not in ['index.html', 'offers.html']:
                products[slug]['category_page'] = fn

    # Mega-menu sub-items (from index.html only once)
    if fn == 'index.html':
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
                            'category_page': cat_pg
                        }

no_img = [p for p in products.values() if not p['image']]
with_img = [p for p in products.values() if p['image']]
print(f'Total unique products: {len(products)}')
print(f'With image: {len(with_img)} | Without image: {len(no_img)}')
print('Sample with image:', [(p['title'], p['price']) for p in with_img[:10]])
print('Sample without image:', [(p['title'], p['category_page']) for p in no_img[:15]])

with open('clean_products.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2)
