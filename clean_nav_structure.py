import re
from bs4 import BeautifulSoup

with open('nav_perfect_12.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

pens_item_html = """
<li class="DesktopNavigationItem_desktop-nav-item__fMWfR has-mega-menu">
  <div class="DesktopNavigationItem_desktop-nav-item-inner__k4keK">
    <a href="pens.html" style="justify-content:center" class="swan-link swan-link-skin-unstyled swan-py-5 swan-px-3">
      <p class="swan-font-skin-body-small swan-text-color-standard swan-text-align-center swan-m-0">
        <span>Pens</span>
      </p>
    </a>
  </div>
  <ul aria-label="Pens Submenu" role="list" class="swan-list swan-list-skin-minimal swan-bgc-standard swan-display-flex swan-pt-0 DesktopNavigationItem_desktop-nav-container__WMPzZ">
    <li class="swan-bounded-content swan-py-7 swan-px-8 swan-display-flex" style="justify-content: space-between; width: 100%;">
      <ul role="list" class="swan-list swan-list-skin-minimal swan-pt-0" style="width: auto; max-width: 22%; margin-right: 3%;">
        <li>
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Executive Pens</div></div>
          <ul role="list" class="swan-list swan-list-skin-minimal">
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Personalised Executive Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Submarine Sleek Metal Roller Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Submarine Artistic Plastic Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Engraved Metal Pens</a></li>
          </ul>
        </li>
      </ul>
      <ul role="list" class="swan-list swan-list-skin-minimal swan-pt-0" style="width: auto; max-width: 22%; margin-right: 3%;">
        <li>
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Premium Pens</div></div>
          <ul role="list" class="swan-list swan-list-skin-minimal">
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Premium Magnetic Metal Roller Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Premium Matte Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Premium Brass Metal Golden Ball Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Parker Vector Metal Rollerball Pens</a></li>
          </ul>
        </li>
      </ul>
      <ul role="list" class="swan-list swan-list-skin-minimal swan-pt-0" style="width: auto; max-width: 22%; margin-right: 3%;">
        <li>
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Value &amp; Bulk Pens</div></div>
          <ul role="list" class="swan-list swan-list-skin-minimal">
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Wooden Finish Metal Ball Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Triangle Wire Clip Ball Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Stylus Touch Ball Pens</a></li>
            <li><a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Bulk Promotional Pens</a></li>
          </ul>
        </li>
      </ul>
      <div style="width: auto; max-width: 20%; text-align: center;">
        <a href="pens.html" style="text-decoration: none; color: inherit;">
          <img src="https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/pens/Pens_Flyout_Executive" alt="Pens" style="width: 130px; height: 130px; border-radius: 8px; object-fit: cover;">
          <p class="swan-font-skin-body-standard-bold swan-mt-2">Custom Printed &amp; Engraved Pens</p>
        </a>
      </div>
    </li>
    <li style="width: 100%; border-top: 1px solid #e6e6e6; padding: 12px 32px; background: #fafafa;">
      <a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-standard-bold">See All Pens &rarr;</a>
    </li>
  </ul>
</li>
"""

pens_soup = BeautifulSoup(pens_item_html, 'html.parser').find('li')

main_ul = soup.find('ul', class_='main-nav-list')
items = main_ul.find_all('li', recursive=False)

# Insert Pens before Drinkware (item 10)
drinkware_item = None
for itm in items:
    p = itm.find('p')
    if p and 'Drinkware' in p.get_text():
        drinkware_item = itm
        break

if drinkware_item:
    drinkware_item.insert_before(pens_soup)
else:
    main_ul.append(pens_soup)

with open('nav_perfect_12.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

final_items = main_ul.find_all('li', recursive=False)
print('Total categories now in nav_perfect_12.html:', len(final_items))
for i, itm in enumerate(final_items):
    p = itm.find('p')
    print(str(i+1) + '. ' + (p.get_text(strip=True) if p else 'N/A'))
