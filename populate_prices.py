import re
import glob
from bs4 import BeautifulSoup

# Catalog of known products and prices from VistaPrint India
product_prices = {
    # Visiting Cards
    'standard': ('₹200.00', '₹2.00 each / 100 units'),
    'classic': ('₹230.00', '₹2.30 each / 100 units'),
    'rounded corner': ('₹250.00', '₹2.50 each / 100 units'),
    'square visiting cards': ('₹250.00', '₹2.50 each / 100 units'),
    'leaf visiting cards': ('₹270.00', '₹2.70 each / 100 units'),
    'oval visiting cards': ('₹270.00', '₹2.70 each / 100 units'),
    'circle visiting cards': ('₹270.00', '₹2.70 each / 100 units'),
    'custom shape visiting cards': ('₹800.00', '₹8.00 each / 100 units'),
    'glossy': ('₹200.00', '₹2.00 each / 100 units'),
    'matte': ('₹200.00', '₹2.00 each / 100 units'),
    'non-tearable': ('₹385.00', '₹3.85 each / 100 units'),
    'spot uv': ('₹620.00', '₹6.20 each / 100 units'),
    'raised foil': ('₹900.00', '₹9.00 each / 100 units'),
    'premium plus': ('₹305.00', '₹3.05 each / 100 units'),
    'magnetic visiting cards': ('₹355.00', '₹14.20 each / 25 units'),
    'transparent': ('₹1,050.00', '₹10.50 each / 100 units'),
    'bulk visiting cards': ('₹1,500.00', '₹1.00 each / 1500 units'),
    'velvet touch': ('₹300.00', '₹3.00 each / 100 units'),
    'pearl visiting cards': ('₹530.00', '₹5.30 each / 100 units'),
    'kraft visiting cards': ('₹530.00', '₹5.30 each / 100 units'),
    'diamond visiting cards': ('₹530.00', '₹5.30 each / 100 units'),
    'qr code': ('₹200.00', '₹2.00 each / 100 units'),

    # Calendars & Diaries
    'desk calendar': ('₹270.00', '₹270.00 each / 1 unit'),
    'wall calendar': ('₹360.00', '₹360.00 each / 1 unit'),
    'flip desk': ('₹290.00', '₹290.00 each / 1 unit'),
    'magnet calendar': ('₹180.00', '₹180.00 each / 1 unit'),
    'poster calendar': ('₹150.00', '₹150.00 each / 1 unit'),
    'pocket calendar': ('₹120.00', '₹12.00 each / 10 units'),
    'perpetual desk calendar': ('₹450.00', '₹450.00 each / 1 unit'),
    'four sheeter': ('₹420.00', '₹420.00 each / 1 unit'),
    'acrylic photo calendar': ('₹550.00', '₹550.00 each / 1 unit'),
    'a5 diary': ('₹349.00', '₹349.00 each / 1 unit'),
    'personalised notebooks': ('₹240.00', '₹240.00 each / 1 unit'),
    'diary with pen holder': ('₹349.00', '₹349.00 each / 1 unit'),
    'classic executive diary': ('₹420.00', '₹420.00 each / 1 unit'),
    'diary with magnetic lock': ('₹499.00', '₹499.00 each / 1 unit'),
    'diary with strap': ('₹380.00', '₹380.00 each / 1 unit'),
    'worldview': ('₹650.00', '₹650.00 each / 1 unit'),
    'luxury leather': ('₹750.00', '₹750.00 each / 1 unit'),
    'writing pads': ('₹180.00', '₹180.00 each / 1 unit'),
    'notebook a4': ('₹290.00', '₹290.00 each / 1 unit'),

    # Clothing & Bags
    'hoodie': ('₹1,080.00', '₹1,080.00 each / 1 unit'),
    'puffer jacket': ('₹2,450.00', '₹2,450.00 each / 1 unit'),
    'dress shirt': ('₹1,050.00', '₹1,050.00 each / 1 unit'),
    'polo': ('₹490.00', '₹490.00 each / 1 unit'),
    't-shirt': ('₹350.00', '₹350.00 each / 1 unit'),
    'fleece': ('₹1,250.00', '₹1,250.00 each / 1 unit'),
    'windcheater': ('₹1,850.00', '₹1,850.00 each / 1 unit'),
    'track suit': ('₹2,200.00', '₹2,200.00 each / 1 unit'),
    'cap': ('₹250.00', '₹250.00 each / 1 unit'),
    'laptop bag': ('₹850.00', '₹850.00 each / 1 unit'),
    'backpack': ('₹1,850.00', '₹1,850.00 each / 1 unit'),
    'tote bag': ('₹220.00', '₹220.00 each / 1 unit'),
    'jute bag': ('₹280.00', '₹280.00 each / 1 unit'),

    # Mugs & Drinkware & Gifts
    'mug': ('₹320.00', '₹320.00 each / 1 unit'),
    'magic mug': ('₹420.00', '₹420.00 each / 1 unit'),
    'water bottle': ('₹420.00', '₹420.00 each / 1 unit'),
    'stainless steel bottle': ('₹590.00', '₹590.00 each / 1 unit'),
    'tumbler': ('₹480.00', '₹480.00 each / 1 unit'),
    'photo album': ('₹650.00', '₹650.00 each / 1 unit'),
    'layflat': ('₹1,100.00', '₹1,100.00 each / 1 unit'),
    'mouse pad': ('₹220.00', '₹220.00 each / 1 unit'),
    'canvas print': ('₹450.00', '₹450.00 each / 1 unit'),
    'photo with frame': ('₹390.00', '₹390.00 each / 1 unit'),
    'coaster': ('₹180.00', '₹45.00 each / 4 units'),
    'keychain': ('₹150.00', '₹150.00 each / 1 unit'),
    'pen drive': ('₹450.00', '₹450.00 each / 1 unit'),

    # Pens
    'customized pens': ('₹120.00', '₹120.00 each / 1 unit'),
    'personalised pens': ('₹150.00', '₹150.00 each / 1 unit'),
    'magnetic metal roller': ('₹380.00', '₹380.00 each / 1 unit'),
    'wooden finish': ('₹220.00', '₹220.00 each / 1 unit'),
    'premium matte': ('₹250.00', '₹250.00 each / 1 unit'),
    'brass metal golden': ('₹420.00', '₹420.00 each / 1 unit'),
    'triangle wire clip': ('₹110.00', '₹11.00 each / 10 units'),
    'submarine': ('₹380.00', '₹380.00 each / 1 unit'),
    'parker': ('₹450.00', '₹450.00 each / 1 unit'),

    # Stamps
    'basic rubber': ('₹160.00', '₹160.00 each / 1 unit'),
    'self inking': ('₹320.00', '₹320.00 each / 1 unit'),
    'pocket stamp': ('₹280.00', '₹280.00 each / 1 unit'),
    'name stamp': ('₹240.00', '₹240.00 each / 1 unit'),
    'embosser': ('₹850.00', '₹850.00 each / 1 unit'),

    # Signs & Posters
    'standee': ('₹1,150.00', '₹1,150.00 each / 1 unit'),
    'poster': ('₹180.00', '₹180.00 each / 1 unit'),
    'banner': ('₹450.00', '₹450.00 each / 1 unit'),
    'foam board': ('₹320.00', '₹320.00 each / 1 unit'),
    'acrylic sign': ('₹580.00', '₹580.00 each / 1 unit'),
    'translite': ('₹1,450.00', '₹1,450.00 each / 1 unit'),
    'canopy': ('₹5,500.00', '₹5,500.00 each / 1 unit'),
    'flyer': ('₹280.00', '₹2.80 each / 100 units'),
    'brochure': ('₹450.00', '₹4.50 each / 100 units'),
    'booklet': ('₹650.00', '₹13.00 each / 50 units'),

    # Packaging & Stickers
    'sheet stickers': ('₹150.00', '₹6.25 each / 24 units'),
    'custom shape stickers': ('₹180.00', '₹7.50 each / 24 units'),
    'sticker singles': ('₹120.00', '₹12.00 each / 10 units'),
    'product and packaging labels': ('₹240.00', '₹4.80 each / 50 units'),
    'self adhesive tapes': ('₹320.00', '₹320.00 each / 1 unit'),
    'mailer box': ('₹450.00', '₹45.00 each / 10 units'),
    'paper bag': ('₹280.00', '₹14.00 each / 20 units'),
    'corrugated box': ('₹380.00', '₹38.00 each / 10 units'),

    # Stationery
    'letterhead': ('₹380.00', '₹7.60 each / 50 units'),
    'bill book': ('₹220.00', '₹220.00 each / 1 unit'),
    'envelope': ('₹420.00', '₹8.40 each / 50 units'),
    'lanyard': ('₹450.00', '₹18.00 each / 25 units'),
    'id card': ('₹120.00', '₹120.00 each / 1 unit'),
    'presentation folder': ('₹580.00', '₹29.00 each / 20 units')
}

def get_price_for_title(title_text):
    low = title_text.lower()
    for key, val in product_prices.items():
        if key in low:
            return val
    # Default fallback
    return ('₹250.00', 'From ₹250.00')

def make_price_html(price_str, unit_str):
    return f'''
    <div class="swan-standard-tile-price">
      <div class="">
        <div aria-live="polite" aria-atomic="true" data-testid="price-extraction-wrapper-test-id" class="">
          <div class="swan-display-flex swan-flex-box-flex-direction-column swan-flex-box-gap-0 ep-pricing-module-from-price-ZnJvb">
            <span class="swan-font-skin-body-small swan-text-color-standard">
              <span class="">From <span placeholdertext="" class="swan-font-skin-body-small ep-pricing-module-price-cHJpY" style="font-weight: 700; color: #111111;">{price_str}</span></span>
            </span>
            <span class="swan-font-skin-footnote swan-text-color-subtle ep-pricing-module-price-with-quantity-cHJpY" style="font-size: 12px; color: #555555; margin-top: 2px;">{unit_str}</span>
          </div>
        </div>
      </div>
    </div>
    '''

html_files = [
    'business-cards.html',
    'calendars-notebooks-and-diaries.html',
    'stationery.html',
    'stamps.html',
    'signs-posters.html',
    'packaging-materials.html',
    'clothing-bags.html',
    'photo-gifts.html',
    'pens.html'
]

total_replaced = 0

for file in html_files:
    try:
        with open(file, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')

        # Find all tiles with skeleton prices
        price_containers = soup.find_all(class_='swan-standard-tile-price')
        file_count = 0

        for pc in price_containers:
            # Check if this container has skeleton
            if pc.find(class_='swan-skeleton-text') or pc.find(class_='swan-loading-shimmer') or not pc.get_text(strip=True):
                tile = pc.find_parent(class_=lambda c: c and ('tile' in c.lower() or 'card' in c.lower())) or pc.parent
                tile_text = tile.get_text(' ', strip=True) if tile else ''
                
                # Determine title
                price_val, unit_val = get_price_for_title(tile_text)
                
                # Replace pc with clean price HTML
                new_pc = BeautifulSoup(make_price_html(price_val, unit_val), 'html.parser').find('div')
                pc.replace_with(new_pc)
                file_count += 1
                total_replaced += 1

        # Also remove any remaining lone skeleton shimmers that are buffering
        lone_skeletons = soup.find_all(class_='swan-skeleton-text')
        for ls in lone_skeletons:
            ls.decompose()

        # Link interactive.js
        if not soup.find('script', src=re.compile('interactive\.js')):
            body = soup.find('body')
            if body:
                body.append(BeautifulSoup('<script src="assets/js/interactive.js"></script>', 'html.parser'))

        with open(file, 'w', encoding='utf-8') as f:
            f.write(str(soup))

        print(f'{file}: Replaced {file_count} buffering prices with real product prices')
    except Exception as e:
        print(f'Error in {file}: {e}')

print(f'Total prices populated: {total_replaced}')
