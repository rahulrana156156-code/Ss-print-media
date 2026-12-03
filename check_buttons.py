from bs4 import BeautifulSoup

for page in ['index.html', 'business-cards.html']:
    with open(page, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    buttons = soup.find_all('button')
    print(f'=== {page}: {len(buttons)} buttons ===')
    for idx, b in enumerate(buttons[:20]):
        text = b.get_text(strip=True)
        aria = b.get('aria-label')
        bclass = b.get('class')
        print(f'{idx+1}. text="{text}" aria="{aria}" class={bclass}')
