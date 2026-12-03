import os
import re
from bs4 import BeautifulSoup, NavigableString

html_files = [
    'index.html',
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

BRAND_NAME = 'SS Print Media'
PHONE_DISPLAY = '+91 98734 83250'
PHONE_HREF = 'tel:+919873483250'
LOGO_PATH = 'assets/images/ss-print-media-logo.png'
ICON_PATH = 'assets/images/ss-print-media-icon.png'

def replace_brand_text(text):
    text = re.sub(r'02522-669393', PHONE_DISPLAY, text)
    text = re.sub(r'VistaPrint\s+India', BRAND_NAME, text, flags=re.IGNORECASE)
    text = re.sub(r'Vistaprint\.in', BRAND_NAME, text, flags=re.IGNORECASE)
    text = re.sub(r'Vistaprint', BRAND_NAME, text, flags=re.IGNORECASE)
    text = re.sub(r'Vista\s+Privacy\s+and\s+Cookie\s+Policy', f'{BRAND_NAME} Privacy and Cookie Policy', text, flags=re.IGNORECASE)
    return text

for filename in html_files:
    if not os.path.exists(filename):
        continue

    with open(filename, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    # 1. Favicon
    for icon_link in soup.find_all('link', rel=lambda r: r and 'icon' in (r if isinstance(r, list) else [r])):
        icon_link['href'] = ICON_PATH

    # 2. Title
    if soup.title and soup.title.string:
        soup.title.string = replace_brand_text(soup.title.string)

    # 3. Header Logo Links
    for logo_a in soup.find_all('a', attrs={'aria-label': re.compile(r'Return to Home Page', re.I)}):
        logo_a['aria-label'] = f'{BRAND_NAME} - Return to Home Page'
        logo_a['href'] = 'index.html'
        is_mobile = 'logo_secondary-logo-link__hYR1s' in (logo_a.get('class') or [])
        if is_mobile:
            logo_a['style'] = 'text-decoration:none;display:flex;align-items:center;position:absolute;left:50%;top:50%;transform:translate(-50%, -50%);'
        else:
            logo_a['style'] = 'text-decoration:none;display:flex;align-items:center;width:auto;min-width:130px;'

        img = logo_a.find('img')
        if img:
            img['src'] = LOGO_PATH
            img['alt'] = BRAND_NAME
            if is_mobile:
                img['style'] = 'height:38px;width:auto;max-width:120px;object-fit:contain;display:block;'
            else:
                img['style'] = 'height:58px;width:auto;max-width:190px;object-fit:contain;display:block;'

    # 3b. Footer Logo (replace VistaprintLogo.svg / brand logos in footer)
    footer = soup.find('footer')
    if footer:
        for fimg in footer.find_all('img'):
            fsrc = fimg.get('src', '')
            if 'VistaprintLogo' in fsrc or 'VistaPrint_' in fsrc:
                fimg['src'] = LOGO_PATH
                fimg['alt'] = BRAND_NAME
                fimg['style'] = 'max-width:190px;width:100%;height:auto;background:#ffffff;padding:12px 16px;border-radius:10px;display:block;object-fit:contain;'

    # 4. Header Help / Contact Link
    help_li = soup.find(id='mount-help-link')
    if help_li:
        for a in help_li.find_all('a'):
            a['href'] = PHONE_HREF
            if a.get('aria-label'):
                a['aria-label'] = replace_brand_text(a['aria-label'])
        for el in help_li.find_all(attrs={'aria-label': True}):
            el['aria-label'] = replace_brand_text(el['aria-label'])

    # 5. Update visible text nodes & safe attributes (skip script/style)
    for node in soup.find_all(string=True):
        if node.parent and node.parent.name in ['script', 'style', 'noscript']:
            continue
        orig = str(node)
        updated = replace_brand_text(orig)
        if updated != orig:
            node.replace_with(NavigableString(updated))

    for tag in soup.find_all(attrs={'aria-label': re.compile(r'02522-669393|vistaprint', re.I)}):
        tag['aria-label'] = replace_brand_text(tag['aria-label'])

    for tag in soup.find_all('img', attrs={'alt': re.compile(r'vistaprint', re.I)}):
        tag['alt'] = replace_brand_text(tag['alt'])

    # 6. Cache-bust interactive.js and embed floating contact widget directly in HTML
    for sc in soup.find_all('script', src=re.compile(r'assets/js/interactive\.js')):
        sc['src'] = 'assets/js/interactive.js?v=3'

    for old_el in soup.find_all(id=['ss-floating-contact-css', 'ss-contact-widget']):
        old_el.decompose()

    floating_css = '''<style id="ss-floating-contact-css">
#ss-contact-widget {
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: 9999999;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
#ss-contact-fab {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 13px 20px;
  border: none;
  border-radius: 9999px;
  background: #b80c34;
  color: #ffffff;
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 0.01em;
  cursor: pointer;
  box-shadow: 0 10px 28px rgba(184, 12, 52, 0.36), 0 4px 12px rgba(0, 0, 0, 0.18);
  transition: transform 0.2s ease, background 0.2s ease, box-shadow 0.2s ease;
}
#ss-contact-fab:hover {
  background: #9a092b;
  transform: translateY(-2px);
  box-shadow: 0 14px 32px rgba(184, 12, 52, 0.44), 0 6px 14px rgba(0, 0, 0, 0.22);
}
#ss-contact-fab .ss-fab-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: #25D366;
  box-shadow: 0 0 0 3px rgba(37, 211, 102, 0.28);
}
#ss-contact-popup {
  position: absolute;
  bottom: 64px;
  right: 0;
  width: 310px;
  background: #ffffff;
  border-radius: 16px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.22), 0 4px 16px rgba(0, 0, 0, 0.08);
  border: 1px solid #e5e7eb;
  overflow: hidden;
  display: none;
  opacity: 0;
  transform: translateY(10px) scale(0.97);
  transition: opacity 0.2s ease, transform 0.2s ease;
}
#ss-contact-popup.ss-open {
  display: block;
  opacity: 1;
  transform: translateY(0) scale(1);
}
.ss-popup-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 16px;
  background: linear-gradient(135deg, #111827 0%, #1f2937 100%);
  color: #ffffff;
}
.ss-popup-brand {
  display: flex;
  align-items: center;
  gap: 10px;
}
.ss-popup-brand img {
  width: 34px;
  height: 34px;
  border-radius: 8px;
  background: #ffffff;
  padding: 3px;
  object-fit: contain;
}
.ss-popup-title {
  font-size: 14px;
  font-weight: 700;
  line-height: 1.2;
  color: #ffffff;
  margin: 0;
}
.ss-popup-subtitle {
  font-size: 12px;
  color: #d1d5db;
  margin: 2px 0 0 0;
}
#ss-contact-close {
  background: rgba(255, 255, 255, 0.14);
  border: none;
  color: #ffffff;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  font-size: 18px;
  line-height: 1;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
#ss-contact-close:hover {
  background: rgba(255, 255, 255, 0.28);
}
.ss-popup-body {
  padding: 14px 16px 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  background: #ffffff;
}
.ss-popup-note {
  font-size: 12.5px;
  color: #4b5563;
  margin: 0 0 2px 0;
  line-height: 1.4;
}
.ss-contact-option {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 11px 14px;
  border-radius: 12px;
  text-decoration: none !important;
  border: 1px solid #e5e7eb;
  background: #f9fafb;
  transition: background 0.15s ease, border-color 0.15s ease, transform 0.15s ease;
}
.ss-contact-option:hover {
  background: #ffffff;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}
.ss-contact-option.ss-opt-call:hover { border-color: #b80c34; }
.ss-contact-option.ss-opt-wa:hover { border-color: #25D366; }
.ss-opt-icon {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  color: #ffffff;
}
.ss-opt-call .ss-opt-icon { background: #b80c34; }
.ss-opt-wa .ss-opt-icon { background: #25D366; }
.ss-opt-text { display: flex; flex-direction: column; }
.ss-opt-title { font-size: 14px; font-weight: 700; color: #111827; line-height: 1.2; }
.ss-opt-sub { font-size: 12px; color: #6b7280; margin-top: 2px; }
</style>'''

    floating_widget_html = '''<div id="ss-contact-widget">
  <div aria-hidden="true" aria-label="Contact SS Print Media" id="ss-contact-popup" role="dialog">
    <div class="ss-popup-header">
      <div class="ss-popup-brand">
        <img alt="SS Print Media" src="assets/images/ss-print-media-icon.png"/>
        <div>
          <div class="ss-popup-title">SS Print Media</div>
          <div class="ss-popup-subtitle">+91 98734 83250</div>
        </div>
      </div>
      <button aria-label="Close contact popup" id="ss-contact-close" type="button">&times;</button>
    </div>
    <div class="ss-popup-body">
      <p class="ss-popup-note">Quick support for custom prints, bulk orders &amp; quotes:</p>
      <a class="ss-contact-option ss-opt-call" href="tel:+919873483250" id="ss-popup-call">
        <span aria-hidden="true" class="ss-opt-icon">
          <svg fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" viewBox="0 0 24 24" width="20"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
        </span>
        <span class="ss-opt-text">
          <span class="ss-opt-title">Call Us Now</span>
          <span class="ss-opt-sub">+91 98734 83250</span>
        </span>
      </a>
      <a class="ss-contact-option ss-opt-wa" href="https://wa.me/919873483250" id="ss-popup-whatsapp" rel="noopener noreferrer" target="_blank">
        <span aria-hidden="true" class="ss-opt-icon">
          <svg fill="currentColor" height="21" viewBox="0 0 24 24" width="21"><path d="M12.031 2c-5.516 0-9.969 4.453-9.969 9.969 0 1.766.469 3.484 1.344 5l-1.406 5.156 5.281-1.375c1.469.797 3.109 1.219 4.75 1.219 5.516 0 9.969-4.453 9.969-9.969s-4.453-10-9.969-10zm5.813 14.125c-.25.703-1.438 1.344-1.984 1.422-.531.078-1.203.109-1.938-.125-.453-.141-1.031-.328-1.766-.656-3.094-1.344-5.109-4.469-5.266-4.672-.156-.203-1.266-1.688-1.266-3.219s.797-2.281 1.078-2.594c.281-.313.609-.391.813-.391.203 0 .406 0 .594.016.188.016.438-.078.688.531.25.609.859 2.094.938 2.25.078.156.125.344.016.547-.109.203-.156.344-.313.531-.156.188-.328.422-.469.563-.156.156-.313.328-.141.641.172.313.781 1.297 1.672 2.094 1.156 1.031 2.125 1.359 2.438 1.516.313.156.484.125.672-.078.188-.203.781-.906.984-1.219.203-.313.406-.266.688-.156.281.109 1.797.844 2.109 1 .313.156.516.234.594.359.078.125.078.734-.172 1.438z"/></svg>
        </span>
        <span class="ss-opt-text">
          <span class="ss-opt-title">WhatsApp Us</span>
          <span class="ss-opt-sub">+91 98734 83250</span>
        </span>
      </a>
    </div>
  </div>
  <button aria-controls="ss-contact-popup" aria-expanded="false" aria-label="Contact SS Print Media via Call or WhatsApp" id="ss-contact-fab" type="button">
    <span aria-hidden="true" class="ss-fab-dot"></span>
    <svg aria-hidden="true" fill="none" height="18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" viewBox="0 0 24 24" width="18"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
    <span>Call / WhatsApp</span>
  </button>
</div>'''

    if soup.head:
        soup.head.append(BeautifulSoup(floating_css, 'html.parser'))
    if soup.body:
        soup.body.append(BeautifulSoup(floating_widget_html, 'html.parser'))

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(str(soup))

    print(f'Updated branding & phone on {filename}')
