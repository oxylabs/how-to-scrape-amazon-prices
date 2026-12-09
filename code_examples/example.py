import csv
import os
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

API_URL = "https://webapi.oxylabs.io/v1/scrape"
HEADERS = {"Authorization": f"Bearer {os.environ['OXYLABS_WEB_API_KEY']}"}
RETRY_STATUSES = {408, 429, 500, 502, 503, 504}
HISTORY_FILE = Path("amazon_price_history.csv")
FIELDS = ["scraped_at", "asin", "title", "price", "currency", "stock"]


def scrape(endpoint: str, payload: dict, retries: int = 3) -> dict:
    for attempt in range(retries + 1):
        response = requests.post(
            f"{API_URL}/{endpoint}",
            headers=HEADERS,
            json={**payload, "output": ["json"]},
            timeout=180,
        )
        if response.status_code in RETRY_STATUSES and attempt < retries:
            time.sleep(5 * 2**attempt)
            continue
        response.raise_for_status()
        return response.json()["results"][0]["json"]


def get_search_prices(query: str, domain: str = "com", pages: int = 1) -> list[dict]:
    data = scrape("amazon/search", {"query": query, "domain": domain, "pages": pages})
    return [
        {
            "title": p.get("title"),
            "asin": p.get("asin"),
            "price": p.get("price"),
            "currency": p.get("currency"),
            "rating": p.get("rating"),
            "url": p.get("url"),
        }
        for p in data.get("results", {}).get("organic", [])
    ]


def get_product_price(asin: str, domain: str = "com") -> dict:
    data = scrape(
        "amazon/product",
        {"query": asin, "domain": domain, "autoselect_variant": True},
    )
    return {
        "asin": asin,
        "title": data.get("title"),
        "price": data.get("price"),
        "currency": data.get("currency"),
        "stock": data.get("stock"),
        "rating": data.get("rating"),
    }


def get_seller_offers(asin: str, domain: str = "com") -> list[dict]:
    data = scrape("amazon/pricing", {"query": asin, "domain": domain})
    return [
        {
            "asin": asin,
            "seller": o.get("seller"),
            "price": o.get("price"),
            "currency": o.get("currency"),
            "condition": o.get("condition"),
        }
        for o in data.get("pricing", [])
    ]


def last_known_prices() -> dict:
    if not HISTORY_FILE.exists():
        return {}
    with HISTORY_FILE.open() as f:
        return {row["asin"]: row["price"] for row in csv.DictReader(f)}


def save_prices(rows: list[dict]) -> None:
    previous = last_known_prices()
    is_new = not HISTORY_FILE.exists()
    with HISTORY_FILE.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        if is_new:
            writer.writeheader()
        for row in rows:
            row["scraped_at"] = datetime.now(timezone.utc).isoformat()
            old_price = previous.get(row["asin"])
            if old_price and str(row["price"]) != old_price:
                print(f"Price change for {row['asin']}: {old_price} -> {row['price']}")
            writer.writerow(row)


if __name__ == "__main__":
    # 1. Prices from search results
    search_df = pd.DataFrame(get_search_prices("wireless earbuds"))
    search_df.to_csv("amazon_search_prices.csv", index=False)

    # 2. Track the current price of selected products
    asins = ["B0935DN1BN", "B07FZ8S74R"]
    save_prices([get_product_price(asin) for asin in asins])

    # 3. Compare offers from multiple sellers
    offers_df = pd.DataFrame(get_seller_offers("B07FZ8S74R"))
    offers_df.to_csv("amazon_seller_offers.csv", index=False)
