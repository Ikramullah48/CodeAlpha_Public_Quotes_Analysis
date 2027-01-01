"""Scrape quotes, authors, and tags from the Quotes to Scrape practice website."""
import argparse
import time
from pathlib import Path
import requests
import pandas as pd
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {"User-Agent": "EducationalDataAnalyticsProject/1.0 (student project)"}

def scrape(pages=10, delay=1.0):
    rows = []
    with requests.Session() as session:
        session.headers.update(HEADERS)
        for page in range(1, pages + 1):
            url = f"{BASE_URL}page/{page}/"
            try:
                response = session.get(url, timeout=20)
                if response.status_code == 404:
                    print(f"Page {page} not found; stopping.")
                    break
                response.raise_for_status()
            except requests.RequestException as exc:
                print(f"Could not fetch {url}: {exc}")
                break

            soup = BeautifulSoup(response.text, "html.parser")
            quote_cards = soup.select("div.quote")
            if not quote_cards:
                print(f"No quote cards found on page {page}; stopping.")
                break

            for card in quote_cards:
                quote = card.select_one("span.text")
                author = card.select_one("small.author")
                tags = [tag.get_text(strip=True) for tag in card.select("div.tags a.tag")]
                rows.append({
                    "quote": quote.get_text(" ", strip=True) if quote else "",
                    "author": author.get_text(" ", strip=True) if author else "",
                    "tags": "|".join(tags),
                    "source_page": page,
                    "source_url": url
                })
            print(f"Page {page}: collected {len(quote_cards)} quotes")
            time.sleep(delay)

    return pd.DataFrame(rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scrape Quotes to Scrape")
    parser.add_argument("--pages", type=int, default=10, help="Maximum pages to scrape")
    parser.add_argument("--delay", type=float, default=1.0, help="Delay between pages in seconds")
    args = parser.parse_args()

    df = scrape(max(1, args.pages), max(0.5, args.delay))
    if df.empty:
        raise SystemExit("No data collected. Check your internet connection or website availability.")
    output = Path(__file__).resolve().parents[1] / "data" / "scraped_quotes.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False, encoding="utf-8-sig")
    print(f"Saved {len(df)} rows to {output}")
