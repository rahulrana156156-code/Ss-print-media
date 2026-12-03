import os
import re
from bs4 import BeautifulSoup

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

for filename in html_files:
    if not os.path.exists(filename):
        continue
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')

        # 1. Remove mount-my-account (Sign In) and mount-cart (Cart/Payment)
        for mount_id in ['mount-my-account', 'mount-cart']:
            elem = soup.find(id=mount_id)
            if elem:
                elem.decompose()

        # 2. Also remove any remaining buttons or links with aria-label="Sign In" or aria-label="Cart"
        for tag in soup.find_all(['button', 'a'], attrs={'aria-label': re.compile(r'^(?:Sign In|Cart)$', re.I)}):
            # If inside an li, remove the parent li
            li = tag.find_parent('li')
            if li and li.find_parent('nav', attrs={'aria-label': 'Header links'}):
                li.decompose()
            else:
                tag.decompose()

        # 3. Footer: remove 'My Account' links
        footer = soup.find('footer')
        if footer:
            for a in footer.find_all('a'):
                if a.get_text(strip=True).lower() == 'my account':
                    li = a.find_parent('li')
                    if li:
                        li.decompose()
                    else:
                        a.decompose()

        # 4. Also add a clean CSS rule ensuring no lingering cart/login popups appear
        custom_hide_css = '''
<style id="custom-clean-header-css">
#mount-my-account,
#mount-cart,
[aria-label="Sign In"],
[aria-label="Cart"],
a[href*="/cart"],
a[href*="/checkout"],
a[href*="/signin"],
a[href*="/login"] {
  display: none !important;
}
</style>
'''
        # If not present in head, add it
        head = soup.find('head')
        if head and not soup.find(id='custom-clean-header-css'):
            head.append(BeautifulSoup(custom_hide_css, 'html.parser'))

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(str(soup))

        print(f'{filename}: Successfully removed login details and payment gateway while preserving all prices!')
    except Exception as e:
        print(f'Error processing {filename}: {e}')
