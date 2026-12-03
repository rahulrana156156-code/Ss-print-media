from bs4 import BeautifulSoup
import re

files = [
    'index.html', 'offers.html', 'business-cards.html', 'calendars-notebooks-and-diaries.html',
    'stationery.html', 'stamps.html', 'signs-posters.html', 'packaging-materials.html',
    'clothing-bags.html', 'photo-gifts.html', 'pens.html'
]

for fn in files:
    with open(fn, 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')

    vis_vp = [
        str(n).strip()
        for n in soup.find_all(string=True)
        if n.parent.name not in ['script', 'style'] and re.search(r'vista|cimpress', str(n), re.I)
    ]
    ext = [
        a.get('href')
        for a in soup.find_all('a')
        if not (
            re.match(r'^([a-z0-9\-_]+\.html|#.*|tel:.*)$', a.get('href', ''), re.I)
            or 'wa.me/919873483250' in a.get('href', '')
        )
    ]
    # Check non-cloudinary vistaprint URLs anywhere in HTML
    vp_urls = [
        u for u in re.findall(r'https?://[^\s"\'<>)]+vistaprint[^\s"\'<>)]*', html, re.I)
        if 'cms.cloudinary.vpsvc.com' not in u
    ]
    js_void = len(soup.find_all('a', href='javascript:void(0)'))
    prices = len(soup.find_all(string=re.compile(r'₹')))
    print(f'{fn:36s} | vis_vp={len(vis_vp)} | ext_a={len(ext)} | vp_urls={len(vp_urls)} | js_void={js_void} | prices={prices}')
    if vis_vp:
        print('  VIS_VP:', vis_vp[:3])
    if ext:
        print('  EXT_A:', ext[:5])
    if vp_urls:
        print('  VP_URLS:', vp_urls[:3])
