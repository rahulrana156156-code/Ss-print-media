import os
from bs4 import BeautifulSoup
import re

with open('nav_markup_complete.html', 'r', encoding='utf-8') as f:
    nav_html = f.read()

# Add categories 10, 11, 12 if not present
pens_html = """
<!-- 10. PENS -->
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
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Value & Bulk Pens</div></div>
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
          <p class="swan-font-skin-body-standard-bold swan-mt-2">Custom Printed & Engraved Pens</p>
        </a>
      </div>
    </li>
    <li style="width: 100%; border-top: 1px solid #e6e6e6; padding: 12px 32px; background: #fafafa;">
      <a href="pens.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-standard-bold">See All Pens &rarr;</a>
    </li>
  </ul>
</li>

<!-- 11. DRINKWARE -->
<li class="DesktopNavigationItem_desktop-nav-item__fMWfR has-mega-menu">
  <div class="DesktopNavigationItem_desktop-nav-item-inner__k4keK">
    <a href="photo-gifts.html" style="justify-content:center" class="swan-link swan-link-skin-unstyled swan-py-5 swan-px-3">
      <p class="swan-font-skin-body-small swan-text-color-standard swan-text-align-center swan-m-0">
        <span>Drinkware</span>
      </p>
    </a>
  </div>
  <ul aria-label="Drinkware Submenu" role="list" class="swan-list swan-list-skin-minimal swan-bgc-standard swan-display-flex swan-pt-0 DesktopNavigationItem_desktop-nav-container__WMPzZ">
    <li class="swan-bounded-content swan-py-7 swan-px-8 swan-display-flex" style="justify-content: space-between; width: 100%;">
      <ul role="list" class="swan-list swan-list-skin-minimal swan-pt-0" style="width: auto; max-width: 28%; margin-right: 3%;">
        <li>
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Water Bottles & Flasks</div></div>
          <ul role="list" class="swan-list swan-list-skin-minimal">
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Custom Water Bottles</a></li>
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Matt Black Stainless Steel Bottles</a></li>
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Temperature Display Flasks</a></li>
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Insulated Sports Sippers</a></li>
          </ul>
        </li>
      </ul>
      <ul role="list" class="swan-list swan-list-skin-minimal swan-pt-0" style="width: auto; max-width: 28%; margin-right: 3%;">
        <li>
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Coffee Mugs & Tumblers</div></div>
          <ul role="list" class="swan-list swan-list-skin-minimal">
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Vacuum Coffee Mugs</a></li>
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Personalised Photo Mugs</a></li>
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Colour Changing Magic Mugs</a></li>
            <li><a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Customised Travel Tumblers</a></li>
          </ul>
        </li>
      </ul>
      <div style="width: auto; max-width: 25%; text-align: center;">
        <a href="photo-gifts.html" style="text-decoration: none; color: inherit;">
          <img src="https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/photo-gifts/drinkware/Drinkware_Flyout" alt="Drinkware" style="width: 130px; height: 130px; border-radius: 8px; object-fit: cover;">
          <p class="swan-font-skin-body-standard-bold swan-mt-2">Personalised Custom Drinkware</p>
        </a>
      </div>
    </li>
    <li style="width: 100%; border-top: 1px solid #e6e6e6; padding: 12px 32px; background: #fafafa;">
      <a href="photo-gifts.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-standard-bold">See All Drinkware &rarr;</a>
    </li>
  </ul>
</li>

<!-- 12. CUSTOM WINTERWEAR -->
<li class="DesktopNavigationItem_desktop-nav-item__fMWfR has-mega-menu">
  <div class="DesktopNavigationItem_desktop-nav-item-inner__k4keK">
    <a href="clothing-bags.html" style="justify-content:center" class="swan-link swan-link-skin-unstyled swan-py-5 swan-px-3">
      <p class="swan-font-skin-body-small swan-text-color-standard swan-text-align-center swan-m-0">
        <span>Custom Winterwear</span>
      </p>
    </a>
  </div>
  <ul aria-label="Custom Winterwear Submenu" role="list" class="swan-list swan-list-skin-minimal swan-bgc-standard swan-display-flex swan-pt-0 DesktopNavigationItem_desktop-nav-container__WMPzZ">
    <li class="swan-bounded-content swan-py-7 swan-px-8 swan-display-flex" style="justify-content: space-between; width: 100%;">
      <ul role="list" class="swan-list swan-list-skin-minimal swan-pt-0" style="width: auto; max-width: 28%; margin-right: 3%;">
        <li>
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Hoodies & Sweatshirts</div></div>
          <ul role="list" class="swan-list swan-list-skin-minimal">
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Embroidered Hoodies</a></li>
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Custom Printed Pullover Hoodies</a></li>
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Swiss Military Zipper Hoodies</a></li>
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Marks & Spencer High Neck Sweatshirts</a></li>
          </ul>
        </li>
      </ul>
      <ul role="list" class="swan-list swan-list-skin-minimal swan-pt-0" style="width: auto; max-width: 28%; margin-right: 3%;">
        <li>
          <div class="swan-mb-2"><div class="swan-font-skin-body-standard-bold">Jackets & Fleeces</div></div>
          <ul role="list" class="swan-list swan-list-skin-minimal">
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Men's Puffer Jacket</a></li>
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Pepe Jeans Piccadilly Jackets</a></li>
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Pepe Jeans Westminster Windcheater</a></li>
            <li><a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-small swan-py-1">Custom Fleece Jackets</a></li>
          </ul>
        </li>
      </ul>
      <div style="width: auto; max-width: 25%; text-align: center;">
        <a href="clothing-bags.html" style="text-decoration: none; color: inherit;">
          <img src="https://cms.cloudinary.vpsvc.com/image/upload/c_scale,dpr_auto,f_auto,w_240/India%20LOB/clothing-bags/Winterwear_Flyout" alt="Winterwear" style="width: 130px; height: 130px; border-radius: 8px; object-fit: cover;">
          <p class="swan-font-skin-body-standard-bold swan-mt-2">Premium Custom Winterwear</p>
        </a>
      </div>
    </li>
    <li style="width: 100%; border-top: 1px solid #e6e6e6; padding: 12px 32px; background: #fafafa;">
      <a href="clothing-bags.html" class="swan-link swan-link-skin-unstyled swan-font-skin-body-standard-bold">See All Custom Winterwear &rarr;</a>
    </li>
  </ul>
</li>
"""

if '<!-- 10. PENS -->' not in nav_html:
    last_ul = nav_html.rfind('</ul>')
    if last_ul != -1:
        nav_html = nav_html[:last_ul] + '\n' + pens_html + '\n' + nav_html[last_ul:]
    else:
        nav_html += '\n' + pens_html

with open('nav_all_12_categories.html', 'w', encoding='utf-8') as out:
    out.write(nav_html)

print('Successfully created complete nav_all_12_categories.html!')
