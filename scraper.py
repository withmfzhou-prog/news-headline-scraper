import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

NEWS_SOURCES = {
    "Hacker News": "https://news.ycombinator.com/",
    "TechCrunch": "https://techcrunch.com/",
}


def scrape_hacker_news(limit=10):
    url = NEWS_SOURCES["Hacker News"]
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    items = soup.select(".titleline > a")
    results = []
    for item in items[:limit]:
        title = item.get_text(strip=True)
        href = urljoin(url, item.get("href", ""))
        results.append({"source": "Hacker News", "title": title, "url": href, "category": "Tech"})
    return results


def scrape_techcrunch(limit=10):
    url = NEWS_SOURCES["TechCrunch"]
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    articles = soup.find_all("h2", class_="post-block__title", limit=limit)
    results = []
    for art in articles:
        a = art.find("a")
        if not a:
            continue
        title = a.get_text(strip=True)
        href = urljoin(url, a.get("href", ""))
        results.append({"source": "TechCrunch", "title": title, "url": href, "category": "Tech"})
    return results


def scrape_all(limit=10):
    all_news = []
    try:
        all_news.extend(scrape_hacker_news(limit))
    except Exception as e:
        print(f"Hacker News error: {e}")
    try:
        all_news.extend(scrape_techcrunch(limit))
    except Exception as e:
        print(f"TechCrunch error: {e}")
    return pd.DataFrame(all_news)


if __name__ == "__main__":
    df = scrape_all(limit=10)
    df.to_csv("news_headlines.csv", index=False)
    print(f"Saved {len(df)} headlines to news_headlines.csv")
