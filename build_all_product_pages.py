import json
import os
import re
from bs4 import BeautifulSoup

os.makedirs('products', exist_ok=True)

BRAND_NAME = 'SS Print Media'
PHONE_DISPLAY = '+91 98734 83250'
PHONE_RAW = '+919873483250'
WA_URL = 'https://wa.me/919873483250'

with open('clean_products.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

# Ensure any extra mega-menu items are also present in products
extra_prods = [
    ('Button Badges', 'signs-posters.html', 'From ₹120.00', '₹12.00 each / 10 units'),
    ('USB Flash Drive', 'stationery.html', 'From ₹450.00', 'Custom engraved corporate pen drive'),
]
for etitle, ecat, eprice, eunit in extra_prods:
    eslug = re.sub(r'[^a-z0-9]+', '-', etitle.lower()).strip('-')
    if eslug not in products:
        products[eslug] = {'slug': eslug, 'title': etitle, 'image': '', 'price': eprice, 'unit': eunit, 'category_page': ecat}

# Verified flyout / fallback images
VERIFIED_IMGS = {
    'stamps_self': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/New%20Vistaprint%20Core%20Website/NVHP%20Tiles/IN_NVHPTiles_Stamps_01',
    'stamps_basic': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Trending%20Products/Basic-Rubber-Stamps_01',
    'stamps_pocket': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/Stamps/Pocket%20Stamps%20updated/IN_Pocket-stamps_Overview',
    'stamps_name': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/india%20lob/stamps/signature%20stamps/signature_overview-tab',
    'stamps_emboss': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/Stamps/Seal%20Press%20Stamps%20-%2041%20mm/IN_Seal-Press-Stamps-41-mm_Overview',
    'pens': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/Category%20Images/Prep%20Early%20Category%20Page%20-Notebooks%2C%20Diaries-/Pens/IN_Sleek_Pens',
    'drinkware': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/PhonePe%20Landing%20Page/Custom-Water-Bottles_01',
    'winterwear': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Trending%20Products/Hoodies_01',
    'hamper': 'assets/images/generated/hamper-bottle-coaster-mug.jpg',
    'sipper': 'assets/images/generated/insulated-sports-sipper.jpg',
    'cards': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/New%20Vistaprint%20Core%20Website/NVHP%20Tiles/IN_NVHPTiles_VistingCards_01',
    'stationery': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/New%20Arrivals/Custom_Document_Files',
    'packaging': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Labels%2C%20Stickers%20and%20Packaging/Sheet-Stickers_01',
    'signs': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Explore%20More/Photo-With-Frame01',
    'calendars': 'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Trending%20Products/wall_calendar_HP',
}

# Fill missing images via keyword fuzzy match + generated assets + category defaults
with_img = [p for p in products.values() if p.get('image')]

def words(s):
    return set(re.findall(r'[a-z0-9]+', s.lower())) - {'custom', 'personalised', 'personalized', 'printed', 'with', 'and', 'for', 'the', 'new', 'bulk'}

for p in products.values():
    t_low = p['title'].lower()
    if 'hamper' in t_low and 'bottle' in t_low:
        p['image'] = VERIFIED_IMGS['hamper']
    elif 'sipper' in t_low:
        p['image'] = VERIFIED_IMGS['sipper']
    elif 'custom drinkware' in t_low:
        p['image'] = VERIFIED_IMGS['drinkware']

    if not p.get('image'):
        pw = words(p['title'])
        best = None
        best_score = 0
        for w in with_img:
            ww = words(w['title'])
            overlap = len(pw & ww)
            if overlap > best_score:
                score = overlap + (0.5 if p.get('category_page') == w.get('category_page') else 0)
                if score > best_score:
                    best_score = score
                    best = w
        if best and best_score >= 1:
            p['image'] = best['image']
        else:
            cat = p.get('category_page', '')
            if 'business-cards' in cat: p['image'] = VERIFIED_IMGS['cards']
            elif 'stamps' in cat: p['image'] = VERIFIED_IMGS['stamps_self']
            elif 'pens' in cat: p['image'] = VERIFIED_IMGS['pens']
            elif 'clothing' in cat: p['image'] = VERIFIED_IMGS['winterwear']
            elif 'packaging' in cat: p['image'] = VERIFIED_IMGS['packaging']
            elif 'signs' in cat: p['image'] = VERIFIED_IMGS['signs']
            elif 'calendar' in cat: p['image'] = VERIFIED_IMGS['calendars']
            elif 'photo-gifts' in cat: p['image'] = VERIFIED_IMGS['drinkware']
            else: p['image'] = VERIFIED_IMGS['stationery']

    # Also ensure non-empty price & valid root category page
    valid_cats = {
        'business-cards.html', 'calendars-notebooks-and-diaries.html', 'stationery.html',
        'stamps.html', 'signs-posters.html', 'packaging-materials.html',
        'clothing-bags.html', 'photo-gifts.html', 'pens.html'
    }
    if p.get('category_page') not in valid_cats:
        p['category_page'] = ''
    if not p.get('category_page'):
        if any(k in t_low for k in ['card', 'uv', 'foil', 'velvet', 'tearable', 'holder', 'qr code']): p['category_page'] = 'business-cards.html'
        elif any(k in t_low for k in ['calendar', 'diary', 'notebook', 'planner', 'pad']): p['category_page'] = 'calendars-notebooks-and-diaries.html'
        elif any(k in t_low for k in ['stamp', 'emboss']): p['category_page'] = 'stamps.html'
        elif any(k in t_low for k in ['shirt', 'polo', 'hoodie', 'jacket', 'cap', 'bag', 'tote', 'fleece', 'jersey', 'track']): p['category_page'] = 'clothing-bags.html'
        elif any(k in t_low for k in ['mug', 'bottle', 'sipper', 'tumbler', 'album', 'frame', 'coaster', 'magnet', 'hamper', 'mouse']): p['category_page'] = 'photo-gifts.html'
        elif any(k in t_low for k in ['pen', 'roller', 'ballpoint', 'parker', 'submarine']): p['category_page'] = 'pens.html'
        elif any(k in t_low for k in ['sticker', 'label', 'box', 'tape', 'mailer', 'tag', 'ribbon', 'pouch']): p['category_page'] = 'packaging-materials.html'
        elif any(k in t_low for k in ['sign', 'poster', 'banner', 'standee', 'flyer', 'brochure', 'booklet', 'tent', 'canopy']): p['category_page'] = 'signs-posters.html'
        else: p['category_page'] = 'stationery.html'

    if not p.get('price'):
        cat = p['category_page']
        if cat == 'business-cards.html': p['price'], p['unit'] = 'From ₹200.00', '₹2.00 each / 100 units'
        elif cat == 'clothing-bags.html': p['price'], p['unit'] = 'From ₹490.00', 'Custom print & embroidery available'
        elif cat == 'calendars-notebooks-and-diaries.html': p['price'], p['unit'] = 'From ₹270.00', 'Bulk corporate pricing available'
        elif cat == 'stamps.html': p['price'], p['unit'] = 'From ₹160.00', 'Precision ink impression'
        elif cat == 'pens.html': p['price'], p['unit'] = 'From ₹120.00', 'Laser engraving & pad printing'
        elif cat == 'packaging-materials.html': p['price'], p['unit'] = 'From ₹180.00', 'Waterproof & custom die-cut options'
        elif cat == 'signs-posters.html': p['price'], p['unit'] = 'From ₹280.00', 'Vibrant indoor & outdoor finishes'
        elif cat == 'photo-gifts.html': p['price'], p['unit'] = 'From ₹320.00', 'Individual gift packaging included'
        else: p['price'], p['unit'] = 'From ₹250.00', 'Bulk office stationery rates available'

with open('clean_products.json', 'w', encoding='utf-8') as f:
    json.dump(products, f, indent=2)

# Category profile generator (for rich specs, finishes, and FAQs on every product page)
CAT_PROFILES = {
    'business-cards.html': {
        'name': 'Visiting Cards',
        'material': '350 GSM / 400 GSM Art Card & Specialty Papers',
        'print': 'Full-colour CMYK Offset / Digital + Optional Spot UV & Foil',
        'size': '89 mm × 51 mm (Standard) / Custom Die-Cut',
        'turnaround': '24 – 48 Hours Dispatch',
        'finishes': ['Matte Lamination', 'Glossy Finish', 'Spot UV Highlight', 'Velvet Soft-Touch'],
        'desc': 'Make an unforgettable first impression with precision-cut custom visiting cards printed on crisp, durable cardstock. Ideal for founders, sales teams, clinics, and studios.',
        'faqs': [
            ('Can I print on both front and back?', 'Yes! Both single-sided and double-sided full-colour CMYK printing options are available with optional QR code integration.'),
            ('What artwork format should I send?', 'Share your logo or design in PDF, CDR, AI, or high-resolution PNG on WhatsApp (+91 98734 83250), or ask our design desk to lay it out for you.'),
            ('What is the minimum order quantity?', 'Starter packs begin at 100 cards, with deeper volume discounts starting at 500 and 1000 units.')
        ]
    },
    'clothing-bags.html': {
        'name': 'Clothing, Caps & Bags',
        'material': '100% Combed Cotton / Heavy Fleece / Durable Canvas & Nylon',
        'print': 'HD DTF Print, Screen Printing & Multi-Thread Embroidery',
        'size': 'Unisex & Tailored Fit (S, M, L, XL, XXL, 3XL)',
        'turnaround': '3 – 5 Business Days Dispatch',
        'finishes': ['Left Chest Embroidery', 'Front + Back Logo Print', 'Vibrant DTF Print', 'Sublimation Branding'],
        'desc': 'Outsource team uniforms, event merchandise, and corporate winterwear built for comfort and daily durability with crisp brand embroidery or long-lasting full-colour prints.',
        'faqs': [
            ('Can we order mixed sizes in one bulk order?', 'Yes, you can mix sizes S through 3XL within the same order quantity at no extra setup charge.'),
            ('Should I choose embroidery or printing?', 'Embroidery is recommended for polo shirts, formal shirts, caps, hoodies, and laptop bags; full-colour DTF/screen printing is ideal for promotional t-shirts.'),
            ('Is there any minimum quantity?', 'Many apparel styles start from just 1 unit for samples, with wholesale corporate rates from 25+ pieces.')
        ]
    },
    'calendars-notebooks-and-diaries.html': {
        'name': 'Calendars, Notebooks & Diaries',
        'material': 'PU Leatherette Cover / 170 GSM & 80 GSM Natural Shade Paper',
        'print': 'Blind Deboss, Gold/Silver Foil, UV Logo & Full-Colour Cover Print',
        'size': 'A5 / A4 Executive & Standard Desk/Wall Formats',
        'turnaround': '3 – 5 Business Days Dispatch',
        'finishes': ['UV Colour Logo Print', 'Gold / Silver Foil Emboss', 'Blind Debossing', 'Full-Bleed Custom Cover'],
        'desc': 'Keep your brand on clients’ desks all year long with custom 2027 calendars, executive leatherette diaries, and spiral/hardbound corporate notebooks.',
        'faqs': [
            ('Can we customize every page of the 2027 calendar?', 'Yes! Desk and wall calendars support full-colour company branding, custom event dates, and photos on every monthly sheet.'),
            ('How is logo branding applied on leatherette diaries?', 'We offer crisp metallic foil stamping, blind debossing, and full-colour UV printing on diary covers.'),
            ('Do you supply bulk Diwali & New Year gifting packs?', 'Yes, we pack diaries together with matching metal pens and gift boxes for pan-India corporate distribution.')
        ]
    },
    'stamps.html': {
        'name': 'Stamps & Ink',
        'material': 'High-Density Flash Polymer / Precision Vulcanized Rubber',
        'print': 'Laser-Engraved Clean Impression Stamp Pad',
        'size': 'Round (30mm/40mm), Rectangular & Pocket Sizes',
        'turnaround': 'Same / Next Business Day Dispatch',
        'finishes': ['Blue Ink Pad', 'Black Ink Pad', 'Red / Violet Ink', 'Self-Inking Mechanism'],
        'desc': 'Crisp, smudge-free official company stamps, signature stamps, and seal embossers engineered for thousands of clean impressions on invoices, contracts, and certificates.',
        'faqs': [
            ('How many impressions does a self-inking stamp last?', 'Each pre-inked cartridge delivers 3,000 to 5,000+ sharp impressions and can be easily refilled.'),
            ('Can I include my company logo inside the stamp?', 'Yes! Send your black-and-white logo or authorized signatory text via WhatsApp (+91 98734 83250) for layout approval.'),
            ('What ink colours are available?', 'Standard Blue, Jet Black, Official Red, and Violet inks are stocked for immediate dispatch.')
        ]
    },
    'pens.html': {
        'name': 'Custom Pens',
        'material': 'Anodized Brass / Matte Metal / ABS Polymer Body',
        'print': 'Precision Fiber-Laser Engraving & UV Pad Printing',
        'size': 'Standard Executive Grip (Blue/Black Smooth Ballpoint or Roller)',
        'turnaround': '2 – 4 Business Days Dispatch',
        'finishes': ['Silver/Gold Laser Engraving', 'Full-Colour UV Barrel Print', 'Gift Box Packaging'],
        'desc': 'Smooth-writing executive rollerballs and promotional pens precision-engraved with your company name or recipient monogram for conferences, events, and client gifts.',
        'faqs': [
            ('Can individual employee names be engraved on each pen?', 'Yes! Variable-name engraving is available for executive gifting orders.'),
            ('What refill type do these pens use?', 'They use standard easy-to-replace blue or black ballpoint / rollerball refills.'),
            ('Is gift box packaging included?', 'Premium and executive pens come with sleek individual presentation boxes or sleeves.')
        ]
    },
    'packaging-materials.html': {
        'name': 'Labels, Stickers & Packaging',
        'material': 'Waterproof Vinyl / BOPP / 3-Ply Corrugated & Kraft Board',
        'print': 'HD Solvent / UV Print + Precision Die-Cutting',
        'size': 'Custom Shapes, Rolls, Sheets & Box Dimensions',
        'turnaround': '2 – 4 Business Days Dispatch',
        'finishes': ['Waterproof Matte Vinyl', 'Glossy BOPP', 'Die-Cut Custom Shape', 'Transparent Clear Stock'],
        'desc': 'Elevate your unboxing experience with weatherproof brand stickers, product labels, custom corrugated mailer boxes, hang tags, and branded carry bags.',
        'faqs': [
            ('Are the stickers waterproof and oil-resistant?', 'Our vinyl and BOPP labels are waterproof, tear-resistant, and ideal for jars, bottles, cosmetics, and food boxes.'),
            ('Can stickers be cut to my logo outline?', 'Yes, die-cut custom shape stickers and sheet labels are trimmed precisely to your logo contour.'),
            ('Do you make custom size shipping boxes?', 'Yes, we produce corrugated mailer boxes, tuck-top boxes, and lock-bottom retail boxes in multiple standard sizes.')
        ]
    },
    'signs-posters.html': {
        'name': 'Signs, Posters & Marketing Materials',
        'material': '250–300 GSM Art Paper / Star Flex / Sunboard & Acrylic',
        'print': 'High-Resolution Eco-Solvent / UV Flatbed & Offset Print',
        'size': 'A5 / A4 / A3 Flyers, 6x3ft Standees & Custom Sign Sizes',
        'turnaround': '2 – 4 Business Days Dispatch',
        'finishes': ['Matte Coated Finish', 'High-Gloss UV', 'Rigid 5mm Sunboard', 'Acrylic Backlit Finish'],
        'desc': 'Drive footfall and brand visibility across retail storefronts, trade exhibitions, and promotions with razor-sharp flyers, brochures, roll-up standees, and LED signboards.',
        'faqs': [
            ('Are roll-up standees supplied with the aluminum stand and carry bag?', 'Yes, standees include the printed star-flex banner, sturdy collapsible aluminum base, and padded carry bag.'),
            ('Can flyers and brochures be folded?', 'Yes, bi-fold and tri-fold creasing options are available on 170 GSM and 250 GSM art papers.'),
            ('Are outdoor banners weather-resistant?', 'Our outdoor vinyl banners and acrylic boards use UV-stable, waterproof inks suitable for sun and rain.')
        ]
    },
    'photo-gifts.html': {
        'name': 'Mugs, Drinkware, Albums & Gifts',
        'material': 'Grade-A Ceramic / 304 Stainless Steel / Archival Photo Paper',
        'print': 'Heat-Transfer Sublimation, UV Wrap Print & Laser Etching',
        'size': '325ml Mugs, 500–750ml Bottles & 8x6 / 12x12 Albums',
        'turnaround': '2 – 4 Business Days Dispatch',
        'finishes': ['360° Full-Wrap Print', 'Laser Name/Logo Etch', 'Gift Hamper Box', 'Scratch-Resistant Coating'],
        'desc': 'Memorable personalized mugs, vacuum insulated bottles, photo albums, framed canvas prints, and curated corporate welcome hampers crafted to delight employees and loved ones.',
        'faqs': [
            ('Is the print on coffee mugs microwave safe and fade-proof?', 'Yes, our Grade-A ceramic mugs use permanent sublimation printing that resists peeling and everyday washing.'),
            ('Can you assemble custom gift hampers with our logo on every item?', 'Yes! We curate bottle + mug + diary + pen + polo welcome kits packed in custom branded boxes.'),
            ('What photo resolution works best for albums and canvas prints?', 'Any clear smartphone or DSLR photo (150+ DPI) works well; our team checks image sharpness before printing.')
        ]
    },
    'stationery.html': {
        'name': 'Stationery, Letterheads & Office Supplies',
        'material': '100 GSM Executive Bond / 300 GSM Cover Stock / Satin Lanyards',
        'print': 'Crisp CMYK Offset / Digital & Sublimation Print',
        'size': 'A4 Letterheads, Custom Bill Books, DL/C4 Envelopes & ID Cards',
        'turnaround': '2 – 3 Business Days Dispatch',
        'finishes': ['Executive Bond Paper', 'Perforated Duplicate Pads', 'Pocket Folder Die-Cut', 'Satin Lanyard Print'],
        'desc': 'Present a cohesive corporate identity across every document and office touchpoint with custom letterheads, bill books, presentation folders, ID cards, lanyards, and certificates.',
        'faqs': [
            ('Is letterhead paper compatible with laser and inkjet office printers?', 'Yes, our 100 GSM and 120 GSM uncoated bond letterheads run smoothly through standard office laser/inkjet printers.'),
            ('Can bill books include sequential numbering and duplicate carbonless sheets?', 'Yes, custom invoice books support 2-ply/3-ply NCR carbonless copies and consecutive serial numbers.'),
            ('Can I send an Excel sheet of employee details for ID cards?', 'Yes, send your Excel/CSV list and photos via WhatsApp (+91 98734 83250) and we handle bulk variable-data layout.')
        ]
    }
}

# Build base template for product pages from offers.html (already cleaned of all VistaPrint traces!)
with open('offers.html', 'r', encoding='utf-8') as f:
    BASE_HTML = f.read()

# Fix the 8 flyout images in BASE_HTML and all root pages cleanly first
FLYOUT_REPLACEMENTS = {
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/Stamps%20and%20ink/Stamps_Flyout_SelfInking': VERIFIED_IMGS['stamps_self'],
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/Stamps%20and%20ink/Stamps_Flyout_BasicRubber': VERIFIED_IMGS['stamps_basic'],
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/Stamps%20and%20ink/Stamps_Flyout_Pocket': VERIFIED_IMGS['stamps_pocket'],
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/Stamps%20and%20ink/Stamps_Flyout_Name': VERIFIED_IMGS['stamps_name'],
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/Stamps%20and%20ink/Stamps_Flyout_Embosser': VERIFIED_IMGS['stamps_emboss'],
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/pens/Pens_Flyout_Executive': VERIFIED_IMGS['pens'],
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/photo-gifts/drinkware/Drinkware_Flyout': VERIFIED_IMGS['drinkware'],
    'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/clothing-bags/Winterwear_Flyout': VERIFIED_IMGS['winterwear'],
}

FOOTER_LINK_MAP = {
    'contact us': 'contact-us.html',
    'bulk order inquiry': 'bulk-orders.html',
    'shipping': 'shipping.html',
    'annual returns': 'returns-guarantee.html',
    'free replacement or full refund': 'returns-guarantee.html',
    'careers': 'careers.html',
    'for investors': 'investors.html',
    'for media': 'media-press.html',
    'sustainability': 'sustainability.html',
    'corporate social responsibility': 'csr.html',
    'terms and conditions': 'terms-and-conditions.html',
    'ss print media privacy and cookie policy': 'privacy-policy.html',
    'copyright matters': 'intellectual-property.html',
    'patents & trademarks': 'intellectual-property.html',
    'twitter (opens in a new window)': 'social-connect.html',
    'facebook (opens in a new window)': 'social-connect.html',
    'instagram (opens in a new window)': 'social-connect.html',
    'youtube (opens in a new window)': 'social-connect.html',
    'home': 'index.html'
}

def slugify(text):
    s = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')
    return s[:70] if s else 'product'

def wire_page_links(soup, prefix=''):
    """Wire all product cards, mega-menu items, anchor bars, header utility links, and footer links."""
    # Scrub VistaPrint / Cimpress from attributes like heading, title, aria-label, alt, placeholder
    for tag in soup.find_all(True):
        for attr in ['heading', 'title', 'aria-label', 'alt', 'placeholder']:
            val = tag.get(attr)
            if isinstance(val, str) and re.search(r'vista|cimpress', val, re.I):
                val = re.sub(r'VistaPrint\s+India', BRAND_NAME, val, flags=re.I)
                val = re.sub(r'Vistaprint\.in', BRAND_NAME, val, flags=re.I)
                val = re.sub(r'Vistaprint', BRAND_NAME, val, flags=re.I)
                val = re.sub(r'Cimpress', BRAND_NAME, val, flags=re.I)
                tag[attr] = val

    # Wire sticky anchor bar tabs to scroll targets on the same page
    if not prefix:
        targets = soup.find_all(class_='anchor-bar-scroll-target')
        for idx, t_el in enumerate(targets):
            if not t_el.get('id'):
                t_el['id'] = f'anchor-sec-{idx}'
        abar = soup.find(class_='swan-anchor-bar-list')
        if abar and targets:
            for idx, a_tab in enumerate(abar.find_all('a')):
                if idx < len(targets):
                    a_tab['href'] = '#' + targets[idx]['id']

    # Fix flyout images
    for im in soup.find_all('img'):
        src = im.get('src', '')
        if src in FLYOUT_REPLACEMENTS:
            src = FLYOUT_REPLACEMENTS[src]
        if prefix and src.startswith('assets/'):
            src = prefix + src
        im['src'] = src

    # Fix favicon / stylesheet links if prefix
    if prefix:
        for link in soup.find_all('link'):
            href = link.get('href', '')
            if href.startswith('assets/'):
                link['href'] = prefix + href
        for st in soup.find_all('style'):
            if st.string and 'assets/' in st.string:
                st.string = re.sub(r"(?<!\.\./)assets/", prefix + "assets/", st.string)
        for tag in soup.find_all(style=True):
            if 'assets/' in tag['style']:
                tag['style'] = re.sub(r"(?<!\.\./)assets/", prefix + "assets/", tag['style'])
        for sc in soup.find_all('script', src=True):
            if sc['src'].startswith('assets/'):
                sc['src'] = prefix + sc['src']

    # Header utility links
    for a in soup.find_all('a'):
        href = a.get('href', '') or ''
        if href.startswith('tel:') or 'wa.me/919873483250' in href:
            continue

        txt_low = (a.get_text(' ', strip=True) or a.get('aria-label', '')).lower().strip()
        if 'skip to main content' in txt_low:
            a['href'] = '#maincontentstart'
            if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
            continue
        if txt_low == 'my favourites' or a.find_parent(id='mount-favorites-header'):
            a['href'] = prefix + 'favourites.html'
            if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
            continue
        if txt_low == 'my projects' or a.find_parent(id='mount-my-projects') or any(k in txt_low for k in ['design services', 'logo maker', 'reorder']):
            a['href'] = prefix + 'design-services.html'
            if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
            continue

        # Footer links -> separate real pages!
        if a.find_parent('footer'):
            mapped_footer = FOOTER_LINK_MAP.get(txt_low)
            if mapped_footer:
                a['href'] = prefix + mapped_footer
                if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
                continue

        # Mega menu sub-item links -> individual product pages or category pages!
        if a.find_parent(class_='DesktopNavigationItem_desktop-nav-container__WMPzZ'):
            if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
            item_txt = re.sub(r'\s*New\s*$', '', a.get_text(' ', strip=True), flags=re.I).strip()
            item_low = item_txt.lower()
            if item_txt and not item_low.startswith('see all') and not item_low.startswith('shop all') and item_low not in ['marketing materials', 'corporate gifts', 'gift hampers']:
                pslug = slugify(item_txt)
                if pslug in products:
                    a['href'] = (prefix + 'products/' + pslug + '.html') if prefix == '' else (pslug + '.html')
                    continue
            elif item_low in ['shop all custom labels', 'shop all labels', 'shop all tags']:
                a['href'] = prefix + 'packaging-materials.html'
                continue
            elif item_low in ['marketing materials']:
                a['href'] = prefix + 'signs-posters.html'
                continue
            elif item_low in ['corporate gifts', 'gift hampers']:
                a['href'] = prefix + 'photo-gifts.html'
                continue

        # Product card tiles -> individual product pages!
        tile = a.find_parent(class_='swan-standard-tile')
        if tile and not a.find_parent('footer') and not a.find_parent('header'):
            if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
            h = tile.find(class_='swan-standard-tile-name') or tile.find(class_='swan-standard-tile-header') or tile.find(['h3', 'h4'])
            t_txt = h.get_text(' ', strip=True) if h else a.get_text(' ', strip=True)
            t_clean = re.sub(r'\s*\d\.\d\s*\(\d+\).*$', '', t_txt).strip()
            t_clean = re.sub(r'\s*(New options|New|Best Seller|SPECIAL OFFER)\s*$', '', t_clean, flags=re.I).strip()
            pslug = slugify(t_clean)
            if pslug in products:
                a['href'] = (prefix + 'products/' + pslug + '.html') if prefix == '' else (pslug + '.html')
                continue

        # Index.html carousel product links (except Explore all categories)
        if not prefix and not a.find_parent('header') and not a.find_parent('footer') and not a.find_parent(id='ss-product-detail-root'):
            parent_box = a.parent
            if parent_box:
                has_img = bool(a.find('img') or parent_box.find('img'))
                heading_sec = a.find_parent('section') or a.find_parent('div', id=True)
                sec_h = heading_sec.find(['h2', 'h3']) if heading_sec else None
                is_cat_carousel = sec_h and 'explore all categories' in sec_h.get_text(' ', strip=True).lower()
                if has_img and not is_cat_carousel:
                    t_cand = ''
                    for el in a.find_all(['p', 'span', 'div', 'h3', 'h4']):
                        tt = el.get_text(' ', strip=True)
                        if tt and 3 <= len(tt) <= 65 and not re.search(r'BUY\s+\d+|From\s+₹|Starting|₹|^\d\.\d|^\(\d+\)$|New|Shop ', tt, re.I):
                            t_cand = tt
                            break
                    if t_cand:
                        pslug = slugify(t_cand)
                        if pslug in products:
                            if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
                            a['href'] = 'products/' + pslug + '.html'
                            continue

        # Catch any leftover #ss-info links on root/subpages
        if href.startswith('#ss-info'):
            if 'data-ss-modal' in a.attrs: del a.attrs['data-ss-modal']
            pslug = slugify(re.sub(r'\s*New\s*$', '', a.get_text(' ', strip=True), flags=re.I).strip())
            if pslug in products:
                a['href'] = (prefix + 'products/' + pslug + '.html') if prefix == '' else (pslug + '.html')
            elif 'label' in txt_low or 'sticker' in txt_low or 'skin' in txt_low:
                a['href'] = prefix + 'packaging-materials.html'
            elif 'marketing' in txt_low:
                a['href'] = prefix + 'signs-posters.html'
            elif 'gift' in txt_low or 'hamper' in txt_low or 'sleeve' in txt_low:
                a['href'] = prefix + 'photo-gifts.html'
            else:
                a['href'] = prefix + 'stationery.html'
            continue

        # Rewrite root .html and products/ links when inside /products/
        if prefix:
            if href.startswith('products/'):
                a['href'] = href[len('products/'):]
            elif re.match(r'^[a-z0-9\-_]+\.html$', href, re.I):
                a['href'] = prefix + href

# ---------------------------------------------------------------------------
# STEP 1: UPDATE ALL 26 ROOT PAGES FIRST (SO HEADER/NAV/FOOTER TEMPLATE IS 100% READY)
# ---------------------------------------------------------------------------
root_pages = [
    'index.html', 'offers.html',
    'business-cards.html', 'calendars-notebooks-and-diaries.html', 'stationery.html',
    'stamps.html', 'signs-posters.html', 'packaging-materials.html',
    'clothing-bags.html', 'photo-gifts.html', 'pens.html',
    'contact-us.html', 'bulk-orders.html', 'shipping.html', 'returns-guarantee.html',
    'careers.html', 'investors.html', 'media-press.html', 'sustainability.html',
    'csr.html', 'terms-and-conditions.html', 'privacy-policy.html',
    'intellectual-property.html', 'social-connect.html', 'design-services.html',
    'favourites.html'
]

for fn in root_pages:
    if not os.path.exists(fn):
        continue
    with open(fn, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    wire_page_links(soup, prefix='')
    # Update interactive.js to v=6
    for sc in soup.find_all('script', src=re.compile(r'assets/js/interactive\.js')):
        sc['src'] = 'assets/js/interactive.js?v=6'
    with open(fn, 'w', encoding='utf-8') as f:
        f.write(str(soup))

print(f'Updated all {len(root_pages)} root pages with footer & product links!')

# ---------------------------------------------------------------------------
# STEP 2: PREPARE TEMPLATE FROM UPDATED offers.html FOR ALL PRODUCTS
# ---------------------------------------------------------------------------
with open('offers.html', 'r', encoding='utf-8') as f:
    template_soup = BeautifulSoup(f.read(), 'html.parser')
wire_page_links(template_soup, prefix='../')
TEMPLATE_STR = str(template_soup)

# Group products by category for Related Products
by_cat = {}
for p in products.values():
    by_cat.setdefault(p['category_page'], []).append(p)

# Extract numeric base price helper
def extract_num(price_str):
    m = re.search(r'₹\s*([\d,]+(?:\.\d+)?)', price_str or '')
    if m:
        try:
            return float(m.group(1).replace(',', ''))
        except:
            pass
    return 250.0

created_count = 0
for slug, prod in products.items():
    cat_pg = prod['category_page']
    prof = CAT_PROFILES.get(cat_pg, CAT_PROFILES['stationery.html'])
    img_url = prod['image']
    if img_url.startswith('assets/'):
        img_url = '../' + img_url

    base_num = extract_num(prod['price'])
    finishes_opts = ''.join(f'<option value="{fin}">{fin}</option>' for fin in prof['finishes'])

    # Related products (4 others from same category)
    siblings = [s for s in by_cat.get(cat_pg, []) if s['slug'] != slug][:4]
    rel_cards = ''
    for rel in siblings:
        r_img = rel['image']
        if r_img.startswith('assets/'):
            r_img = '../' + r_img
        rel_cards += f'''
        <a href="{rel['slug']}.html" style="text-decoration:none;color:inherit;background:#fff;border:1px solid #e5e7eb;border-radius:12px;overflow:hidden;display:flex;flex-direction:column;">
          <div style="background:#f8fafc;height:165px;display:flex;align-items:center;justify-content:center;padding:10px;">
            <img src="{r_img}" alt="{rel['title']}" style="max-width:100%;max-height:100%;object-fit:contain;">
          </div>
          <div style="padding:14px;">
            <div style="font-size:14px;font-weight:700;color:#111827;margin-bottom:6px;line-height:1.3;">{rel['title']}</div>
            <div style="font-size:14px;font-weight:800;color:#b80c34;">{rel['price']}</div>
          </div>
        </a>
        '''

    faqs_html = ''.join(
        f'<div style="border-bottom:1px solid #e5e7eb;padding:14px 0;"><div style="font-weight:700;color:#111827;margin-bottom:4px;">{q}</div><div style="color:#4b5563;font-size:14px;">{a}</div></div>'
        for q, a in prof['faqs']
    )

    wa_default = f"{WA_URL}?text=" + re.sub(r'\s+', '%20', f"Hi SS Print Media, I want to order {prod['title']} ({prod['price']})")

    product_detail_html = f'''
    <div id="ss-product-detail-root" class="swan swan-bounded-content swan-py-6" style="max-width:1240px;margin:0 auto 48px;padding:16px 24px 48px;">
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:36px;align-items:start;margin-bottom:44px;">
        <!-- Left Gallery -->
        <div style="background:#fff;border:1px solid #e5e7eb;border-radius:16px;padding:24px;box-shadow:0 4px 18px rgba(0,0,0,0.04);">
          <div style="background:#f8fafc;border-radius:12px;height:380px;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:16px;">
            <img src="{img_url}" alt="{prod['title']}" style="max-width:100%;max-height:100%;object-fit:contain;border-radius:8px;">
          </div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px;font-size:12.5px;color:#374151;">
            <div style="background:#f9fafb;padding:10px 12px;border-radius:8px;border:1px solid #e5e7eb;">&#10003; Crisp HD CMYK Printing</div>
            <div style="background:#f9fafb;padding:10px 12px;border-radius:8px;border:1px solid #e5e7eb;">&#10003; Custom Logo &amp; Proof Support</div>
            <div style="background:#f9fafb;padding:10px 12px;border-radius:8px;border:1px solid #e5e7eb;">&#10003; {prof['turnaround']}</div>
            <div style="background:#f9fafb;padding:10px 12px;border-radius:8px;border:1px solid #e5e7eb;">&#10003; 100% Replacement Guarantee</div>
          </div>
        </div>

        <!-- Right Details & Configurator -->
        <div style="background:#fff;border:1px solid #e5e7eb;border-radius:16px;padding:28px;box-shadow:0 4px 18px rgba(0,0,0,0.04);">
          <span style="display:inline-block;background:#fef2f2;color:#b80c34;font-size:11.5px;font-weight:800;padding:4px 10px;border-radius:9999px;margin-bottom:10px;text-transform:uppercase;">{prof['name']} &middot; SS Print Media</span>
          <h1 style="font-size:28px;font-weight:800;color:#111827;margin:0 0 8px 0;line-height:1.25;">{prod['title']}</h1>
          <div style="display:flex;align-items:center;gap:8px;margin-bottom:14px;font-size:13.5px;color:#4b5563;">
            <span style="color:#f59e0b;font-weight:700;">&#9733;&#9733;&#9733;&#9733;&#9733; 4.6</span>
            <span>&middot; Verified Quality Print</span>
          </div>
          <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:14px 18px;margin-bottom:16px;">
            <div style="font-size:24px;font-weight:800;color:#b80c34;">{prod['price']}</div>
            <div style="font-size:13px;color:#4b5563;margin-top:2px;">{prod['unit'] or 'Includes custom print setup & digital proof'}</div>
          </div>
          <p style="font-size:14.5px;color:#374151;line-height:1.6;margin:0 0 18px 0;">{prof['desc']}</p>

          <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:14px;">
            <div>
              <label for="ss-p-finish" style="display:block;font-size:12.5px;font-weight:700;color:#111827;margin-bottom:6px;">Print Finish / Option</label>
              <select id="ss-p-finish" style="width:100%;padding:10px 12px;border:1px solid #d1d5db;border-radius:8px;font-size:13.5px;background:#fff;">{finishes_opts}</select>
            </div>
            <div>
              <label for="ss-p-qty" style="display:block;font-size:12.5px;font-weight:700;color:#111827;margin-bottom:6px;">Pack / Quantity Multiplier</label>
              <select id="ss-p-qty" style="width:100%;padding:10px 12px;border:1px solid #d1d5db;border-radius:8px;font-size:13.5px;background:#fff;">
                <option value="1" data-label="1x Starter Pack">1x Starter Pack (Base Rate)</option>
                <option value="2" data-label="2x Value Pack">2x Value Pack (Save 5%)</option>
                <option value="5" data-label="5x Business Pack">5x Business Pack (Save 12%)</option>
                <option value="10" data-label="10x Bulk Corporate Pack">10x Bulk Corporate (Save 20%)</option>
              </select>
            </div>
          </div>

          <div style="margin-bottom:16px;">
            <label for="ss-p-note" style="display:block;font-size:12.5px;font-weight:700;color:#111827;margin-bottom:6px;">Custom Text / Size / Delivery City (Optional)</label>
            <input id="ss-p-note" type="text" placeholder="e.g. Company logo front, delivery to Delhi..." style="width:100%;padding:10px 12px;border:1px solid #d1d5db;border-radius:8px;font-size:13.5px;box-sizing:border-box;">
          </div>

          <div id="ss-p-est" style="font-size:14px;font-weight:700;color:#111827;margin-bottom:16px;">Estimated Order Quote: &#8377;{base_num:,.2f} <span style="font-weight:400;color:#6b7280;font-size:12.5px;">(excl. GST &amp; express shipping)</span></div>

          <div style="display:flex;flex-wrap:wrap;gap:10px;">
            <a id="ss-p-wa-btn" href="{wa_default}" target="_blank" rel="noopener noreferrer" style="flex:1;min-width:190px;text-align:center;background:#25D366;color:#fff;font-weight:800;padding:13px 18px;border-radius:10px;text-decoration:none;font-size:14px;">Order on WhatsApp</a>
            <a href="tel:{PHONE_RAW}" style="flex:1;min-width:180px;text-align:center;background:#b80c34;color:#fff;font-weight:800;padding:13px 18px;border-radius:10px;text-decoration:none;font-size:14px;">Call {PHONE_DISPLAY}</a>
            <button type="button" id="ss-p-fav-btn" style="background:#f3f4f6;color:#111827;border:1px solid #d1d5db;font-weight:700;padding:12px 16px;border-radius:10px;cursor:pointer;font-size:13.5px;">&#9825; Save to Favourites</button>
          </div>
        </div>
      </div>

      <!-- Detailed Specifications & Guidelines -->
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin-bottom:40px;">
        <div style="background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:24px;">
          <h2 style="font-size:19px;font-weight:800;margin:0 0 14px;color:#111827;">Product Specifications</h2>
          <table style="width:100%;border-collapse:collapse;font-size:13.5px;">
            <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:10px 0;color:#6b7280;width:42%;">Category</td><td style="padding:10px 0;font-weight:600;color:#111827;">{prof['name']}</td></tr>
            <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:10px 0;color:#6b7280;">Material / Stock</td><td style="padding:10px 0;font-weight:600;color:#111827;">{prof['material']}</td></tr>
            <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:10px 0;color:#6b7280;">Print Process</td><td style="padding:10px 0;font-weight:600;color:#111827;">{prof['print']}</td></tr>
            <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:10px 0;color:#6b7280;">Standard Dimensions</td><td style="padding:10px 0;font-weight:600;color:#111827;">{prof['size']}</td></tr>
            <tr style="border-bottom:1px solid #e5e7eb;"><td style="padding:10px 0;color:#6b7280;">Dispatch Turnaround</td><td style="padding:10px 0;font-weight:600;color:#111827;">{prof['turnaround']}</td></tr>
            <tr><td style="padding:10px 0;color:#6b7280;">Artwork Formats</td><td style="padding:10px 0;font-weight:600;color:#111827;">PDF, AI, CDR, High-Res PNG/JPG</td></tr>
          </table>
        </div>

        <div style="background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:24px;">
          <h2 style="font-size:19px;font-weight:800;margin:0 0 10px;color:#111827;">Frequently Asked Questions</h2>
          {faqs_html}
        </div>
      </div>

      <!-- Related Products -->
      {f'<div><div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:16px;"><h2 style="font-size:21px;font-weight:800;margin:0;color:#111827;">More in {prof["name"]}</h2><a href="../{cat_pg}" style="color:#b80c34;font-weight:700;text-decoration:none;font-size:14px;">View All {prof["name"]} &rarr;</a></div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px;">{rel_cards}</div></div>' if rel_cards else ''}
    </div>
    <script>
    (function(){{
      var basePrice = {base_num};
      var title = {json.dumps(prod['title'])};
      var slug = {json.dumps(slug)};
      var img = {json.dumps(prod['image'])};
      var priceLabel = {json.dumps(prod['price'])};
      var finEl = document.getElementById('ss-p-finish');
      var qtyEl = document.getElementById('ss-p-qty');
      var noteEl = document.getElementById('ss-p-note');
      var estEl = document.getElementById('ss-p-est');
      var waEl = document.getElementById('ss-p-wa-btn');
      var favEl = document.getElementById('ss-p-fav-btn');

      function updateQuote(){{
        var mult = parseInt(qtyEl.value || '1', 10);
        var disc = mult >= 10 ? 0.80 : (mult >= 5 ? 0.88 : (mult >= 2 ? 0.95 : 1.0));
        var total = Math.round(basePrice * mult * disc);
        estEl.innerHTML = 'Estimated Order Quote: &#8377;' + total.toLocaleString('en-IN') + ' <span style="font-weight:400;color:#6b7280;font-size:12.5px;">(excl. GST &amp; express shipping)</span>';
        var qLabel = qtyEl.options[qtyEl.selectedIndex].getAttribute('data-label') || (mult + 'x');
        var msg = 'Hi SS Print Media, I want to order:\\nProduct: ' + title + '\\nFinish: ' + finEl.value + '\\nQuantity: ' + qLabel + '\\nEstimated Quote: ₹' + total + (noteEl.value ? ('\\nNotes: ' + noteEl.value) : '');
        waEl.href = '{WA_URL}?text=' + encodeURIComponent(msg);
      }}
      finEl.addEventListener('change', updateQuote);
      qtyEl.addEventListener('change', updateQuote);
      noteEl.addEventListener('input', updateQuote);

      function syncFav(){{
        try {{
          var list = JSON.parse(localStorage.getItem('ss_favourites') || '[]');
          var saved = list.some(function(x){{ return x.slug === slug || x.title === title; }});
          favEl.innerHTML = saved ? '&#9829; Saved to Favourites' : '&#9825; Save to Favourites';
        }} catch(e){{}}
      }}
      syncFav();
      favEl.addEventListener('click', function(){{
        try {{
          var list = JSON.parse(localStorage.getItem('ss_favourites') || '[]');
          var idx = list.findIndex(function(x){{ return x.slug === slug || x.title === title; }});
          if(idx >= 0) list.splice(idx, 1);
          else list.push({{ slug: slug, title: title, price: priceLabel, img: img }});
          localStorage.setItem('ss_favourites', JSON.stringify(list));
          syncFav();
        }} catch(e){{}}
      }});
    }})();
    </script>
    '''

    # Inject into fresh copy of TEMPLATE_STR using string replacement on fast markers
    page_html = TEMPLATE_STR
    page_html = re.sub(r'<title>.*?</title>', f'<title>{prod["title"]} | SS Print Media</title>', page_html, count=1, flags=re.S)

    bc_html = (
        '<div id="ovPLqIaFdS2Gpx"><div class="swan swan-bounded-content swan-mt-4 swan-mb-2">'
        '<nav aria-label="breadcrumbs" class="swan-breadcrumbs">'
        '<ol class="swan-list swan-list-skin-minimal" style="display:flex;gap:8px;list-style:none;padding:0;margin:0;font-size:13px;">'
        '<li><a href="../index.html" class="swan-link">Home</a></li>'
        '<li><span>/</span></li>'
        f'<li><a href="../{cat_pg}" class="swan-link">{prof["name"]}</a></li>'
        '<li><span>/</span></li>'
        f'<li><strong>{prod["title"]}</strong></li>'
        '</ol></nav></div></div>'
    )
    page_html = re.sub(r'<div id="ovPLqIaFdS2Gpx">.*?</div>\s*<div id="jt15zUFImaYr1d">', bc_html + '\n<div id="jt15zUFImaYr1d">', page_html, count=1, flags=re.S)

    # Replace inner content of #jt15zUFImaYr1d up to the <div class="swan swan-bounded-content swan-mb-between-sections">
    marker_start = '<div id="jt15zUFImaYr1d">'
    marker_end = '<div class="swan swan-bounded-content swan-mb-between-sections">'
    i1 = page_html.find(marker_start)
    i2 = page_html.find(marker_end)
    if i1 != -1 and i2 != -1:
        page_html = page_html[:i1 + len(marker_start)] + product_detail_html + '</div>' + page_html[i2:]

    with open(f'products/{slug}.html', 'w', encoding='utf-8') as out:
        out.write(page_html)
    created_count += 1

print(f'Successfully generated {created_count} individual product pages inside products/!')
