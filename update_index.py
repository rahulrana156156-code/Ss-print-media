from bs4 import BeautifulSoup
import re

with open('index.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

shimmers = soup.find_all(class_='swan-loading-shimmer')
print('index.html shimmers before:', len(shimmers))

# Remove skeleton/shimmer placeholder classes
for s in shimmers:
    classes = s.get('class', [])
    classes = [c for c in classes if 'shimmer' not in c and 'skeleton' not in c]
    s['class'] = classes

# Link interactive.js if missing
if not soup.find('script', src=lambda s: s and 'interactive.js' in s):
    body = soup.find('body')
    if body:
        script_tag = soup.new_tag('script', src='assets/js/interactive.js')
        body.append(script_tag)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

print('Updated index.html: cleared shimmers and linked interactive.js')
