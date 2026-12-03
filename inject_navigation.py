import os
import re
from bs4 import BeautifulSoup

# 1. Read nav_perfect_12.html
with open('nav_perfect_12.html', 'r', encoding='utf-8') as f:
    nav_soup = BeautifulSoup(f.read(), 'html.parser')

route_map = [
    (re.compile(r'business-cards', re.I), 'business-cards.html'),
    (re.compile(r'calendars-notebooks', re.I), 'calendars-notebooks-and-diaries.html'),
    (re.compile(r'stationery/stamps|rubber-stamps|stamps', re.I), 'stamps.html'),
    (re.compile(r'stationery', re.I), 'stationery.html'),
    (re.compile(r'signs-posters', re.I), 'signs-posters.html'),
    (re.compile(r'packaging-materials|labels-stickers', re.I), 'packaging-materials.html'),
    (re.compile(r'clothing-bags', re.I), 'clothing-bags.html'),
    (re.compile(r'photo-gifts|mugs|drinkware', re.I), 'photo-gifts.html'),
    (re.compile(r'pens', re.I), 'pens.html'),
]

# Rewrite all links in navigation
for a in nav_soup.find_all('a'):
    href = a.get('href', '')
    if not href:
        continue
    if href in ['/', 'https://www.vistaprint.in/', 'https://www.vistaprint.in']:
        a['href'] = 'index.html'
        continue
    matched = False
    for pat, target in route_map:
        if pat.search(href):
            a['href'] = target
            matched = True
            break
    if not matched and ('vistaprint.in' in href or href.startswith('/')):
        a['href'] = 'javascript:void(0)'

nav_clean_html = str(nav_soup)

css_and_interceptor = '''
<style id="custom-megamenu-css">
/* ==========================================================================
   AUTHENTIC 100% FLUSH FULL-SCREEN (100VW) MEGA-MENU
   ========================================================================== */

/* Make Header the single positioned ancestor */
header, [data-testid="site-header"], .site-header {
  position: relative !important;
}

/* Nav ancestors must be static so dropdown positions relative to full-width header */
.main-desktop-nav,
nav[aria-label="Main navigation"],
nav[aria-label="Main navigation"] > div,
.swan-bounded-content:has(.main-desktop-nav),
.main-nav-list,
.DesktopNavigationItem_desktop-nav-item__fMWfR {
  position: static !important;
}

/* Nav items list */
.main-nav-list {
  display: flex !important;
  flex-direction: row !important;
  justify-content: space-between !important;
  align-items: center !important;
  margin: 0 !important;
  padding: 0 !important;
  list-style: none !important;
  width: 100% !important;
}

/* Top-level menu item */
.DesktopNavigationItem_desktop-nav-item__fMWfR {
  display: inline-flex !important;
  align-items: center !important;
  cursor: pointer !important;
}

.DesktopNavigationItem_desktop-nav-item-inner__k4keK {
  display: flex !important;
  align-items: center !important;
  height: 100% !important;
}

.DesktopNavigationItem_desktop-nav-item-inner__k4keK > a {
  padding: 12px 10px !important;
  text-decoration: none !important;
  transition: color 0.15s ease !important;
}

.DesktopNavigationItem_desktop-nav-item-inner__k4keK > a:hover {
  color: #000000 !important;
}

/* 100% Flush Full Screen (100vw) Mega-Menu Container */
.DesktopNavigationItem_desktop-nav-container__WMPzZ {
  display: none !important;
  position: absolute !important;
  top: 100% !important;
  left: 0 !important;
  right: 0 !important;
  width: 100vw !important;
  max-width: 100vw !important;
  transform: none !important;
  background: #ffffff !important;
  box-shadow: 0 20px 45px rgba(0, 0, 0, 0.15) !important;
  border-top: 1px solid #e2e8f0 !important;
  border-bottom: 2px solid #e2e8f0 !important;
  z-index: 999999 !important;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
  flex-direction: column !important;
  box-sizing: border-box !important;
  margin: 0 !important;
  padding: 0 !important;
}

/* Hover trigger to show mega menu */
.DesktopNavigationItem_desktop-nav-item__fMWfR:hover .DesktopNavigationItem_desktop-nav-container__WMPzZ,
.DesktopNavigationItem_desktop-nav-item__fMWfR:focus-within .DesktopNavigationItem_desktop-nav-container__WMPzZ,
.DesktopNavigationItem_desktop-nav-container__WMPzZ:hover {
  display: flex !important;
  opacity: 1 !important;
  pointer-events: auto !important;
}

/* Mega-Menu Inner Bounded Grid */
.DesktopNavigationItem_desktop-nav-container__WMPzZ > .swan-bounded-content:first-child {
  max-width: 1380px !important;
  width: 100% !important;
  margin: 0 auto !important;
  padding: 32px 48px !important;
  display: flex !important;
  justify-content: space-between !important;
  align-items: flex-start !important;
  box-sizing: border-box !important;
  gap: 24px !important;
}

/* Mega-Menu Column Lists */
.DesktopNavigationItem_desktop-nav-container__WMPzZ ul.swan-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
}

.DesktopNavigationItem_desktop-nav-container__WMPzZ .swan-font-skin-body-standard-bold,
.DesktopNavigationItem_desktop-nav-container__WMPzZ div[class*="bold"] {
  font-size: 14px !important;
  font-weight: 700 !important;
  color: #111111 !important;
  margin-bottom: 10px !important;
  letter-spacing: -0.01em !important;
}

.DesktopNavigationItem_desktop-nav-container__WMPzZ a.swan-link {
  font-size: 13px !important;
  color: #4b5563 !important;
  text-decoration: none !important;
  display: block !important;
  padding: 4px 0 !important;
  line-height: 1.5 !important;
  transition: color 0.15s ease, transform 0.15s ease !important;
}

.DesktopNavigationItem_desktop-nav-container__WMPzZ a.swan-link:hover {
  color: #000000 !important;
  text-decoration: underline !important;
}

/* Bottom "See All" Full-Width Bar */
.DesktopNavigationItem_desktop-nav-container__WMPzZ > li:last-child {
  width: 100% !important;
  background: #f8fafc !important;
  border-top: 1px solid #e2e8f0 !important;
  padding: 14px 0 !important;
  box-sizing: border-box !important;
}

.DesktopNavigationItem_desktop-nav-container__WMPzZ > li:last-child a {
  max-width: 1380px !important;
  margin: 0 auto !important;
  padding: 0 48px !important;
  display: block !important;
  font-size: 13px !important;
  font-weight: 700 !important;
  color: #0f172a !important;
  text-decoration: none !important;
}

.DesktopNavigationItem_desktop-nav-container__WMPzZ > li:last-child a:hover {
  color: #000000 !important;
  text-decoration: underline !important;
}

/* Badges inside mega menu */
.DesktopNavigationItem_desktop-nav-container__WMPzZ .swan-badge,
.DesktopNavigationItem_desktop-nav-container__WMPzZ span[style*="font-size: 10px"] {
  background: #eff6ff !important;
  color: #1d4ed8 !important;
  font-size: 10px !important;
  font-weight: 700 !important;
  padding: 2px 6px !important;
  border-radius: 4px !important;
  margin-left: 6px !important;
  text-transform: uppercase !important;
  display: inline-block !important;
}
</style>

<script id="custom-link-interceptor">
document.addEventListener('DOMContentLoaded', function() {
    const routeMap = [
        { pattern: /business-cards/i, target: 'business-cards.html' },
        { pattern: /calendars-notebooks/i, target: 'calendars-notebooks-and-diaries.html' },
        { pattern: /stationery\/stamps|rubber-stamps|stamps/i, target: 'stamps.html' },
        { pattern: /stationery/i, target: 'stationery.html' },
        { pattern: /signs-posters/i, target: 'signs-posters.html' },
        { pattern: /packaging-materials|labels-stickers/i, target: 'packaging-materials.html' },
        { pattern: /clothing-bags/i, target: 'clothing-bags.html' },
        { pattern: /photo-gifts|mugs|drinkware/i, target: 'photo-gifts.html' },
        { pattern: /pens/i, target: 'pens.html' }
    ];

    document.body.addEventListener('click', function(e) {
        const link = e.target.closest('a');
        if (!link) return;
        const href = link.getAttribute('href');
        if (!href || href.startsWith('#') || href.startsWith('javascript:')) return;

        if (href.includes('vistaprint.in') || href.startsWith('/')) {
            e.preventDefault();
            if (href === '/' || href.endsWith('vistaprint.in/')) {
                window.location.href = 'index.html';
                return;
            }
            for (const route of routeMap) {
                if (route.pattern.test(href)) {
                    window.location.href = route.target;
                    return;
                }
            }
            console.log('Stayed on page, prevented navigation to:', href);
        }
    });
});
</script>
'''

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

for file in html_files:
    if not os.path.exists(file):
        continue
    try:
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()

        soup = BeautifulSoup(content, 'html.parser')

        # Replace existing main desktop nav specifically
        target_nav = soup.find('nav', attrs={'aria-label': 'Main navigation'})
        if not target_nav:
            target_nav = soup.find('nav', class_='main-desktop-nav')
        if not target_nav:
            for n in soup.find_all('nav'):
                if n.find('p', string=re.compile('Visiting Cards|Stationery|Calendars')):
                    target_nav = n
                    break

        new_nav_element = BeautifulSoup(nav_clean_html, 'html.parser').find('nav')
        if target_nav and new_nav_element:
            target_nav.replace_with(new_nav_element)
        elif new_nav_element:
            header = soup.find('header')
            if header:
                header.append(new_nav_element)

        # Remove previous custom CSS/scripts if present
        for tag in soup.find_all(id=['custom-megamenu-css', 'custom-link-interceptor']):
            tag.decompose()

        # Inject CSS in head
        head = soup.find('head')
        if head:
            head.append(BeautifulSoup(css_and_interceptor, 'html.parser'))
        else:
            soup.append(BeautifulSoup(css_and_interceptor, 'html.parser'))

        # Also rewrite logo link to index.html
        for a in soup.find_all('a'):
            href = a.get('href', '')
            if 'vistaprint.in' in href or href.startswith('/'):
                if href in ['/', 'https://www.vistaprint.in/', 'https://www.vistaprint.in']:
                    a['href'] = 'index.html'
                else:
                    for pat, target in route_map:
                        if pat.search(href):
                            a['href'] = target
                            break

        with open(file, 'w', encoding='utf-8') as f:
            f.write(str(soup))
        print(f'Successfully updated {file} with edge-to-edge flush full-screen mega-menu')
    except Exception as e:
        print(f'Error updating {file}: {e}')
