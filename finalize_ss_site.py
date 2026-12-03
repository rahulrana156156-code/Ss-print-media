import json
import os
import re
from bs4 import BeautifulSoup, NavigableString

with open('asset_map.json', 'r', encoding='utf-8') as f:
    ASSET_MAP = json.load(f)

BRAND_NAME = 'SS Print Media'
PHONE_DISPLAY = '+91 98734 83250'
PHONE_HREF = 'tel:+919873483250'
LOGO_PATH = 'assets/images/ss-print-media-logo.png'
ICON_PATH = 'assets/images/ss-print-media-icon.png'

# ---------------------------------------------------------------------------
# 1. BUILD offers.html FROM business-cards.html
# ---------------------------------------------------------------------------
def build_offers_page():
    with open('business-cards.html', 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    if soup.title:
        soup.title.string = 'Special Offers & Festive Deals | SS Print Media'

    bc_bread = soup.find(id='ovPLqIaFdS2Gpx')
    if bc_bread:
        bc_bread.clear()
        bc_bread.append(BeautifulSoup(
            '<div class="swan swan-bounded-content swan-mt-4 swan-mb-2">'
            '<nav aria-label="breadcrumbs" class="swan-breadcrumbs">'
            '<ol class="swan-list swan-list-skin-minimal" style="display:flex;gap:8px;list-style:none;padding:0;margin:0;font-size:13px;">'
            '<li><a href="index.html" class="swan-link">Home</a></li>'
            '<li><span>/</span></li>'
            '<li><strong>Special Offers &amp; Bulk Deals</strong></li>'
            '</ol></nav></div>',
            'html.parser'
        ))

    offers_items = [
        ('Standard Visiting Cards (100 Pack)', 'From ₹200.00', '₹2.00 each / 100 units · Best Seller', 'business-cards.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/New%20Vistaprint%20Core%20Website/NVHP%20Tiles/IN_NVHPTiles_VistingCards_01'),
        ('Custom Winterwear & Hoodies (Early Bird)', 'From ₹700.00', 'Up to 25% off corporate & team bulk packs', 'clothing-bags.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/vistaprint%20India%20media/Explore_all_categories_Winterwear-01'),
        ('2027 Desk & Wall Calendars', 'From ₹153.00', 'Early Bird Offer: Up to 25% off', 'calendars-notebooks-and-diaries.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Trending%20Products/wall_calendar_HP'),
        ('Personalised Diary With Pen Holder', 'From ₹349.00', 'Custom company logo embossing available', 'calendars-notebooks-and-diaries.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/New%20Arrivals/Custom_Document_Files'),
        ('Spot UV Visiting Cards', 'From ₹620.00', '₹6.20 each / 100 units · Gloss highlight finish', 'business-cards.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/vistaprint%20India%20media/Explore_all_categories_Business_Cards-1'),
        ('Self-Inking & Rubber Stamps', 'From ₹160.00', 'Same-day dispatch available on bulk orders', 'stamps.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Trending%20Products/Basic-Rubber-Stamps_01'),
        ('Custom Sheet & Shape Stickers', 'From ₹150.00', 'Waterproof & die-cut labels at wholesale rates', 'packaging-materials.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Labels%2C%20Stickers%20and%20Packaging/Sheet-Stickers_01'),
        ('Personalised Engraved Executive Pens', 'From ₹120.00', 'Bulk corporate gifting packs from ₹11/pen', 'pens.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/vistaprint%20India%20media/Submarine_Fountain_Pens'),
        ('Custom Flyers, Banners & Standees', 'From ₹280.00', 'High-impact event & retail displays', 'signs-posters.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Explore%20More/Photo-With-Frame01'),
        ('Employee Welcome Kits & Gift Hampers', 'From ₹750.00', 'Polo + Bottle + Mug + Diary + Pen Combo', 'photo-gifts.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/New%20Arrivals/Pepe_Jeans_Piccadilly_Jackets'),
        ('Custom Stationery, Letterheads & Envelopes', 'From ₹380.00', '50 Letterheads @ ₹7.60 each', 'stationery.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/Explore%20all%20categories/Explore-all-categories_Stamps-01'),
        ('Fleece & Puffer Jackets', 'From ₹1,250.00', 'Embroidered brand logo included on bulk orders', 'clothing-bags.html',
         'https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_450/India%20LOB/NVHP/New%20Home%20Page/NEW%20-%20NVHP%20Tiles/Explore%20More/Fleece-Jacket_01'),
    ]

    cards_html = ''
    for title, price, unit, cat_href, img in offers_items:
        cards_html += f'''
        <div class="swan-standard-tile" style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;overflow:hidden;display:flex;flex-direction:column;transition:box-shadow 0.2s;">
          <a href="{cat_href}" style="text-decoration:none;color:inherit;display:flex;flex-direction:column;height:100%;">
            <div style="background:#f8fafc;height:210px;display:flex;align-items:center;justify-content:center;overflow:hidden;">
              <img src="{img}" alt="{title}" style="width:100%;height:100%;object-fit:cover;">
            </div>
            <div style="padding:16px;display:flex;flex-direction:column;flex:1;justify-content:space-between;">
              <div>
                <span style="display:inline-block;background:#fef2f2;color:#b80c34;font-size:11px;font-weight:700;padding:3px 8px;border-radius:9999px;margin-bottom:8px;">SPECIAL OFFER</span>
                <h3 class="swan-standard-tile-header" style="font-size:15px;font-weight:700;color:#111827;margin:0 0 8px 0;line-height:1.35;">{title}</h3>
              </div>
              <div class="swan-standard-tile-price" style="margin-top:8px;">
                <div class="ep-pricing-module-price-cHJpY" style="font-size:16px;font-weight:800;color:#111827;">{price}</div>
                <div class="ep-pricing-module-price-with-quantity-cHJpY" style="font-size:12px;color:#4b5563;margin-top:2px;">{unit}</div>
              </div>
            </div>
          </a>
        </div>
        '''

    main_content_html = f'''
    <div id="ss-offers-container" class="swan swan-bounded-content swan-py-6">
      <div style="background:linear-gradient(135deg,#111827 0%,#7f1d1d 100%);color:#fff;border-radius:16px;padding:36px 40px;margin-bottom:32px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px;">
        <div style="max-width:650px;">
          <span style="display:inline-block;background:#fef08a;color:#111827;font-size:12px;font-weight:800;padding:4px 10px;border-radius:9999px;margin-bottom:12px;">SS PRINT MEDIA DEALS</span>
          <h1 style="font-size:32px;font-weight:800;margin:0 0 10px 0;color:#fff;">Special Offers, Early Bird &amp; Bulk Combos</h1>
          <p style="font-size:15px;color:#e5e7eb;margin:0;line-height:1.5;">Save up to 25% on custom 2027 calendars, branded winterwear, visiting cards, and corporate gift kits. Click any product for instant quotes or call <strong>{PHONE_DISPLAY}</strong>.</p>
        </div>
        <div style="display:flex;gap:12px;flex-wrap:wrap;">
          <a href="tel:+919873483250" style="background:#ffffff;color:#b80c34;font-weight:800;padding:12px 20px;border-radius:9999px;text-decoration:none;font-size:14px;">Call {PHONE_DISPLAY}</a>
          <a href="https://wa.me/919873483250" target="_blank" rel="noopener noreferrer" style="background:#25D366;color:#ffffff;font-weight:800;padding:12px 20px;border-radius:9999px;text-decoration:none;font-size:14px;">WhatsApp Quote</a>
        </div>
      </div>

      <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px;margin-bottom:40px;">
        {cards_html}
      </div>
    </div>
    '''

    cat_section = soup.find(id='jt15zUFImaYr1d')
    if cat_section:
        cat_section.clear()
        cat_section.append(BeautifulSoup(main_content_html, 'html.parser'))

    with open('offers.html', 'w', encoding='utf-8') as f:
        f.write(str(soup))
    print('Created offers.html!')


build_offers_page()

# ---------------------------------------------------------------------------
# 2. CLEAN & LOCALIZE ALL 11 HTML PAGES
# ---------------------------------------------------------------------------
html_files = [
    'index.html',
    'offers.html',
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

route_rules = [
    (re.compile(r'offer|deals|new launch|shop now', re.I), 'offers.html'),
    (re.compile(r'business-cards|visiting card', re.I), 'business-cards.html'),
    (re.compile(r'calendars-notebooks|diary|diaries|notebook', re.I), 'calendars-notebooks-and-diaries.html'),
    (re.compile(r'stamps', re.I), 'stamps.html'),
    (re.compile(r'flyers|brochures|booklets|postcards|signs-posters|standees|banners|posters|backdrop|canopy', re.I), 'signs-posters.html'),
    (re.compile(r'packaging-materials|labels-stickers|paper-bags|shopping-bags|hang-tags|laptop/skins|ribbons|stickers|tags|tapes|boxes', re.I), 'packaging-materials.html'),
    (re.compile(r'clothing-bags|winterwear|t-shirts|polos|dress-shirts|jackets|hoodies|caps|bags', re.I), 'clothing-bags.html'),
    (re.compile(r'photo-gifts|mugs|drinkware|coasters|magnets|frames|albums|mouse-pads|gift-hampers|calendars', re.I), 'photo-gifts.html'),
    (re.compile(r'\bpens\b', re.I), 'pens.html'),
    (re.compile(r'stationery|letterhead|presentation|binder|document-file|keychain|bookmark|certificate|award|voucher|lanyard|invoice|bill-book|envelope|welcome-kit', re.I), 'stationery.html'),
]

modal_rules = [
    (re.compile(r'my fav|favourit', re.I), 'favourites'),
    (re.compile(r'my project|design service|logo maker|reorder', re.I), 'design'),
    (re.compile(r'bulk order', re.I), 'bulk'),
    (re.compile(r'contact us|help center', re.I), 'contact'),
    (re.compile(r'return|refund|replacement|satisfaction', re.I), 'returns'),
    (re.compile(r'shipping', re.I), 'shipping'),
    (re.compile(r'privacy|cookie', re.I), 'privacy'),
    (re.compile(r'terms', re.I), 'terms'),
    (re.compile(r'career|investor|media|sustain|about', re.I), 'about'),
    (re.compile(r'twitter|facebook|instagram|youtube', re.I), 'social'),
]

def replace_brand_text(text):
    text = re.sub(r'02522-669393', PHONE_DISPLAY, text)
    text = re.sub(r'A\s+CIMPRESS\s+company\s*', '', text, flags=re.I)
    text = re.sub(r'Cimpress', BRAND_NAME, text, flags=re.I)
    text = re.sub(r'VistaPrint\s+India', BRAND_NAME, text, flags=re.I)
    text = re.sub(r'Vistaprint\.in', BRAND_NAME, text, flags=re.I)
    text = re.sub(r'Vistaprint', BRAND_NAME, text, flags=re.I)
    text = re.sub(r'Vista\s+Privacy\s+and\s+Cookie\s+Policy', f'{BRAND_NAME} Privacy and Cookie Policy', text, flags=re.I)
    return text

for filename in html_files:
    with open(filename, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # A. Clean <head>: remove VistaPrint preload/canonical/tracking/telemetry meta & script tags
    if soup.head:
        for link in list(soup.head.find_all('link')):
            rel = link.get('rel') or []
            rel_str = ' '.join(rel).lower()
            href = link.get('href', '')
            if 'canonical' in rel_str or 'alternate' in rel_str:
                link.decompose()
                continue
            if 'preconnect' in rel_str and 'swan.prod' in href:
                link.decompose()
                continue
            if 'preload' in rel_str and ('import-map' in href or link.get('as') in ['script', 'fetch']):
                link.decompose()
                continue
            if href in ASSET_MAP:
                link['href'] = ASSET_MAP[href]

        for meta in list(soup.head.find_all('meta')):
            name = (meta.get('name') or meta.get('property') or '').lower()
            if name in ['vp-bot-score', 'vp-bot-verified', 'vpj', 'ubiktemplate', 'urlid', 'generator', 'ubikbuildversion', 'pagename', 'pagesection', 'pagestage']:
                meta.decompose()
            elif meta.get('content'):
                meta['content'] = replace_brand_text(meta['content'])

        # Clean inline @font-face urls in head <style>
        for st in soup.head.find_all('style'):
            if st.string:
                txt = st.string
                for remote, local in ASSET_MAP.items():
                    if remote in txt:
                        txt = txt.replace(remote, local)
                st.string = txt

    # B. Remove telemetry JSON scripts, ld+json, expCtx, and duplicate inline router scripts
    for sc in list(soup.find_all('script')):
        src = sc.get('src', '')
        stype = sc.get('type', '')
        sc_id = sc.get('id', '')
        txt = sc.string or sc.text or ''

        if 'assets/js/interactive.js' in src:
            sc['src'] = 'assets/js/interactive.js?v=4'
            continue
        if stype in ['application/json', 'application/ld+json']:
            sc.decompose()
            continue
        if 'expCtx' in txt or 'vistaprint.in' in txt or sc_id == 'custom-link-interceptor':
            sc.decompose()
            continue

    # C. Replace inline SVG mask-image URLs in style attributes across whole DOM
    for tag in soup.find_all(style=True):
        st_val = tag['style']
        if 'vistaprint.in' in st_val:
            for remote, local in ASSET_MAP.items():
                if remote in st_val:
                    st_val = st_val.replace(remote, local)
            tag['style'] = st_val

    # D. Strip all data-tracking and legacy `to` attributes (removes hidden vistaprint.in URLs)
    for tag in soup.find_all(attrs={'data-tracking': True}):
        del tag['data-tracking']
    for tag in soup.find_all(attrs={'to': True}):
        del tag['to']

    # E. Rename theme class from swan-theme-vistaprint -> swan-theme-ss-print-media?
    # Note: vistaprint.css styles `.swan-theme-vistaprint`, so let's keep the CSS class functional OR keep it intact since it's a CSS styling class, while removing every visible/link/meta trace.

    # F. Clean all text nodes (including footer copyright "A CIMPRESS company")
    for node in soup.find_all(string=True):
        if node.parent and node.parent.name in ['script', 'style', 'noscript']:
            continue
        orig = str(node)
        updated = replace_brand_text(orig)
        if updated != orig:
            node.replace_with(NavigableString(updated))

    # G. Rewrite EVERY <a> link so zero external VistaPrint/Cimpress URLs or dead javascript:void(0) remain
    for a in soup.find_all('a'):
        href = a.get('href', '') or ''
        text_label = (a.get('aria-label', '') + ' ' + a.get_text(' ', strip=True)).strip()

        # Preserve tel: and SS Print Media WhatsApp
        if href.startswith('tel:') or 'wa.me/919873483250' in href:
            continue

        # Check explicit utility/footer modals first
        matched_modal = None
        for pat, mtype in modal_rules:
            if pat.search(href) or pat.search(text_label):
                matched_modal = mtype
                break

        # Special case: footer "Return Policy" or "Easy Returns" or "Contact us" or "Bulk Order Inquiry"
        if matched_modal and not any(k in href for k in ['business-cards.html', 'clothing-bags.html', 'stationery.html', 'pens.html', 'stamps.html', 'signs-posters.html', 'packaging-materials.html', 'photo-gifts.html', 'calendars-notebooks-and-diaries.html', 'offers.html', 'index.html']):
            a['href'] = '#ss-' + matched_modal
            a['data-ss-modal'] = matched_modal
            for attr in ['target', 'rel']:
                if attr in a.attrs:
                    del a.attrs[attr]
            continue

        # Check if it's already a valid local .html link
        if re.match(r'^[a-z0-9\-_]+\.html$', href, re.I):
            continue

        # Route external vistaprint URLs or javascript:void(0) or /paths to local pages
        target_page = None
        for pat, target in route_rules:
            if pat.search(href) or pat.search(text_label):
                target_page = target
                break

        if target_page:
            a['href'] = target_page
            for attr in ['target', 'rel']:
                if attr in a.attrs:
                    del a.attrs[attr]
        elif href in ['/', 'https://www.vistaprint.in', 'https://www.vistaprint.in/']:
            a['href'] = 'index.html'
        else:
            # Fallback to local SS Print Media info modal (never external redirect, never blank)
            a['href'] = '#ss-info'
            a['data-ss-modal'] = 'about'
            for attr in ['target', 'rel']:
                if attr in a.attrs:
                    del a.attrs[attr]

    # Ensure interactive.js?v=4 is loaded once at bottom of body
    if not soup.find('script', src=re.compile(r'assets/js/interactive\.js')):
        if soup.body:
            sc_tag = soup.new_tag('script', src='assets/js/interactive.js?v=4')
            soup.body.append(sc_tag)

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(str(soup))
    print(f'Cleaned & finalized {filename}')
