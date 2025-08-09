import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

URL = "https://www.pravda.com.ua/"
OUTPUT_FILE = "uk_pravda_articles.json"

def fetch_page(url):
    print(f"Завантаження сторінки: {url}")
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def parse_articles(html):
    print("Парсинг статей...")
    soup = BeautifulSoup(html, "html.parser")
    articles = []
    for div in soup.find_all("div", class_="article_header"):
        a = div.find("a")
        if a and a.text and a.get("href"):
            articles.append({
                "title": a.text.strip(),
                "url": a["href"]
            })
    print(f"Знайдено статей: {len(articles)}")
    return articles

def save_to_json(data, filename):
    print(f"Збереження у файл: {filename}")
    result = {
        "parsed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "articles": data
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print("Збережено успішно.")

def main():
    html = fetch_page(URL)
    articles = parse_articles(html)
    save_to_json(articles, OUTPUT_FILE)

if __name__ == "__main__":
    main()