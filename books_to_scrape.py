import requests, csv

from bs4 import BeautifulSoup
from urllib.parse import urljoin

base = 'https://books.toscrape.com/'

url = base

data = []

while url:
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    for book in soup.find_all('article', class_='product_pod'):
        name = book.find('a', title=True)['title']
        cost = book.find('p', class_='price_color').text
        data.append((name, cost))
    next_btn = soup.find('li', class_='next')
    print(url, response.status_code)
    if next_btn:
        href = next_btn.find('a')['href']
        url = urljoin(url, href)
    else:
        url = None 

with open('books.csv', 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(['Name', 'Cost'])
    writer.writerows(data)

print('Done!')
