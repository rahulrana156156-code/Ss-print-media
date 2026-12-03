import json
import re

with open('clean_products.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

with_img = [p for p in products.values() if p['image']]
no_img = [p for p in products.values() if not p['image']]

# Try matching missing images to existing product images by keyword overlap
def words(s):
    return set(re.findall(r'[a-z0-9]+', s.lower())) - {'custom', 'personalised', 'personalized', 'printed', 'with', 'and', 'for', 'the', 'new', 'bulk'}

still_missing = []
for p in no_img:
    pw = words(p['title'])
    best = None
    best_score = 0
    for w in with_img:
        ww = words(w['title'])
        overlap = len(pw & ww)
        if overlap > best_score and overlap >= 1:
            # boost same category
            if p['category_page'] and p['category_page'] == w['category_page']:
                score = overlap + 0.5
            else:
                score = overlap
            if score > best_score:
                best_score = score
                best = w
    if best and best_score >= 1.5:
        p['image'] = best['image']
    elif best and best_score >= 1:
        p['image'] = best['image']
    else:
        still_missing.append(p)

print(f'After fuzzy match -> Total: {len(products)}, Still missing image: {len(still_missing)}')
for p in still_missing:
    print('  MISSING:', p['title'], '| cat:', p['category_page'])
