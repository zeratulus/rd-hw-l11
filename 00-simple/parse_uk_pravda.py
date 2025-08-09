import requests
from bs4 import BeautifulSoup

URL = "https://www.pravda.com.ua/"

def get_headlines_and_links():
    response = requests.get(URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    results = []

    # Знаходимо всі заголовки новин (наприклад, у <a> з класом "article__title")
    for a in soup.find_all("a", class_="article__title"):
        title = a.get_text(strip=True)
        link = a["href"]
        # Додаємо абсолютне посилання, якщо потрібно
        if link.startswith("/"):
            link = URL.rstrip("/") + link
        results.append({"title": title, "link": link})

    return results

if __name__ == "__main__":
    headlines = get_headlines_and_links()
    for item in headlines:
        print(f"{item['title']}\n{item['link']}\n")