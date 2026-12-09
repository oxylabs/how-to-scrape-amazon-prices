[![Oxylabs promo code](https://github.com/oxylabs/how-to-scrape-amazon-prices/blob/main/11-How-to-scrape-Amazon-Prices.png)](https://oxylabs.io/products/scraper-api/ecommerce/amazon?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&utm_campaign=banner&groupid=877)

<p align="left">
  <a href="https://oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&utm_campaign=banner&groupid=877"><img src="https://img.shields.io/badge/%F0%9F%9A%80_Get_Started-FF6B35?style=for-the-badge" alt="Get started"></a>
  <a href="https://developers.oxylabs.io/products/web-api?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&utm_campaign=banner&groupid=877"><img src="https://img.shields.io/badge/%F0%9F%93%9A_Documentation-4A90E2?style=for-the-badge" alt="Documentation"></a>
  <a href="https://dashboard.oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&utm_campaign=banner&groupid=877"><img src="https://img.shields.io/badge/%F0%9F%93%8A_Dashboard-2EA44F?style=for-the-badge" alt="Dashboard"></a>
  <a href="https://discord.gg/Pds3gBmKMH"><img src="https://img.shields.io/badge/%F0%9F%92%AC_Discord-5865F2?style=for-the-badge" alt="Discord"></a>
  <a href="https://www.youtube.com/@oxylabs"><img src="https://img.shields.io/badge/%E2%96%B6%EF%B8%8F_YouTube-FF0000?style=for-the-badge" alt="YouTube"></a>
</p>

# How to Scrape Amazon Prices

- [Why scrape Amazon prices](#why-scrape-amazon-prices)
- [How Oxylabs Web API scrapes Amazon prices](#how-oxylabs-web-api-scrapes-amazon-prices)
- [Prerequisites](#prerequisites)
- [Step 1: Get your API key](#step-1-get-your-api-key)
- [Step 2: Install the libraries](#step-2-install-the-libraries)
- [Step 3: Send your first request](#step-3-send-your-first-request)
- [Step 4: Scrape prices from Amazon search results](#step-4-scrape-prices-from-amazon-search-results)
- [Step 5: Get the current price of a single product](#step-5-get-the-current-price-of-a-single-product)
- [Step 6: Compare prices from multiple sellers](#step-6-compare-prices-from-multiple-sellers)
- [Step 7: Scrape bestseller prices by category](#step-7-scrape-bestseller-prices-by-category)
- [Step 8: Set the marketplace, location and currency](#step-8-set-the-marketplace-location-and-currency)
- [Step 9: Track price changes over time](#step-9-track-price-changes-over-time)
- [Handling errors and retries](#handling-errors-and-retries)
- [Scaling up: async jobs and cloud delivery](#scaling-up-async-jobs-and-cloud-delivery)
- [The complete code](#the-complete-code)
- [Practical use cases](#practical-use-cases)
- [Why choose Oxylabs](#why-choose-oxylabs)
- [FAQ](#faq)
- [Learn more](#learn-more)
- [Contact us](#contact-us)

This repository shows you how to scrape Amazon prices with Python and [Oxylabs Web API](https://oxylabs.io/products/web-api?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877). You'll send simple API requests and get back structured product data, including the current price, currency, stock availability, ratings and seller name, ready to save to CSV or your database.

The Web API's dedicated Amazon scraper endpoints do the heavy lifting: they load the page, render JavaScript when needed and parse the HTML into clean JSON. You don't need to write selectors or maintain a parser when Amazon changes its page layout. You only decide which pricing data you need.

## Why scrape Amazon prices

Amazon product prices change constantly. Sellers adjust them in response to demand, stock levels, competitor pricing and promotions, and many listings use dynamic pricing that updates several times a day. If you sell on Amazon, compete with Amazon sellers or analyze e-commerce markets, public Amazon pricing data helps you:

- **Monitor competitor pricing** and react when competitors drop prices.
- **Track price changes** and build historical data for trend analysis.
- **Check stock availability** across products and sellers.
- **Compare offers from multiple sellers** on the same product page.
- **Feed pricing data into dashboards, alerts or repricing tools** for your e-commerce business.

Collecting this data by hand doesn't scale. A price scraper collects it automatically and turns it into a structured dataset you can analyze.


## How Oxylabs Web API scrapes Amazon prices

Oxylabs Web API has a generic `/scrape` endpoint that returns any web page as HTML, Markdown, JSON or a screenshot. For Amazon, it also has dedicated scrapers that return parsed fields instead of raw HTML:

| Endpoint | What it returns | Input |
| --- | --- | --- |
| `POST /v1/scrape/amazon/search` | Search results with product titles, prices and ratings | Search keyword |
| `POST /v1/scrape/amazon/product` | One product's title, price, availability, rating, images and variants | ASIN |
| `POST /v1/scrape/amazon/pricing` | Every offer on a listing: all sellers and conditions | ASIN |
| `POST /v1/scrape/amazon/bestsellers` | Bestseller ranking for a category | Category |
| `POST /v1/scrape/amazon/sellers` | A seller's storefront | Seller ID |
| `POST /v1/scrape/amazon` | Parsed fields for any Amazon URL you provide | URL |

Each request returns the same response envelope. The parsed fields of a dedicated scraper are in `results[0].json` when you request `"output": ["json"]`.


> **Disclaimer:** Web Scraper API is currently available to existing customers only — the documentation now lists it as *Web Scraper API (Classic)*. It is kept for customers who already use Web Scraper API. If you are new to Oxylabs, use [Web API](https://oxylabs.io/products/web-api?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877) instead.


## Prerequisites

To follow this tutorial, you need:

- Python 3.9 or later
- An Oxylabs Web API key (see Step 1)
- Basic familiarity with the command line

## Step 1: Get your API key

1. Sign up or log in to the [Oxylabs dashboard](https://dashboard.oxylabs.io/?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877).
2. Click **+ Add product instance** and select **Web API**.
3. Name the instance, optionally set usage limits, and create it.
4. Open the instance and copy your API key.
5. Export the key as an environment variable, so it never ends up in your code:

```bash
export OXYLABS_WEB_API_KEY=your_api_key_here
```

> **Note:** Keep your API key server-side. Never commit it to a public repository.

## Step 2: Install the libraries

Install `requests` to send API requests and `pandas` to work with the scraped data:

```bash
pip install requests pandas
```

## Step 3: Send your first request

Before writing the Python code, check that your key works with a quick cURL request. It returns the search results for "wireless earbuds" on amazon.com:

```bash
curl https://webapi.oxylabs.io/v1/scrape/amazon/search \
  -H "Authorization: Bearer $OXYLABS_WEB_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"query": "wireless earbuds", "domain": "com", "output": ["json"]}'
```

A `200 OK` response means you're ready to go. If you get `401`, check that the API key is exported correctly.

Now create a file named `main.py` and add a small helper function. Every step below uses it:

```python
import os
import time

import requests

API_URL = "https://webapi.oxylabs.io/v1/scrape"
HEADERS = {"Authorization": f"Bearer {os.environ['OXYLABS_WEB_API_KEY']}"}


def scrape(endpoint: str, payload: dict) -> dict:
    """Send a request to a dedicated Amazon scraper and return the parsed JSON."""
    response = requests.post(
        f"{API_URL}/{endpoint}",
        headers=HEADERS,
        json={**payload, "output": ["json"]},
        timeout=180,
    )
    response.raise_for_status()
    return response.json()["results"][0]["json"]
```

## Step 4: Scrape prices from Amazon search results

The `/amazon/search` endpoint takes a search keyword and returns the products listed in the search results, with paid placements marked. Use it to collect the prices of many products at once:

```python
def get_search_prices(query: str, domain: str = "com", pages: int = 1) -> list[dict]:
    data = scrape(
        "amazon/search",
        {"query": query, "domain": domain, "pages": pages},
    )
    products = data.get("results", {}).get("organic", [])
    return [
        {
            "title": product.get("title"),
            "asin": product.get("asin"),
            "price": product.get("price"),
            "currency": product.get("currency"),
            "rating": product.get("rating"),
            "url": product.get("url"),
        }
        for product in products
    ]
```

You can narrow the results down with optional parameters:

- `min_price` and `max_price`: only return products in a price range.
- `sort_by`: use Amazon's own sort keys, e.g. `price-asc-rank`.
- `category_id`: restrict results to an Amazon browse node.
- `pages`: fetch several consecutive result pages. Each page is a separate request.

## Step 5: Get the current price of a single product

When you already know which products to monitor, use `/amazon/product` with the product's ASIN. The ASIN is the 10-character ID in the product URL, e.g. `amazon.com/dp/B0935DN1BN`.

```python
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
```

`autoselect_variant` follows the listing's default variant. Set it when a parent ASIN returns no price, which can happen with products that come in several sizes or colors.

## Step 6: Compare prices from multiple sellers

Popular products are often sold by multiple sellers, with different prices, conditions and delivery terms. The `/amazon/pricing` endpoint returns every offer on a listing:

```python
def get_seller_offers(asin: str, domain: str = "com") -> list[dict]:
    data = scrape("amazon/pricing", {"query": asin, "domain": domain})
    return [
        {
            "asin": asin,
            "seller": offer.get("seller"),
            "price": offer.get("price"),
            "currency": offer.get("currency"),
            "condition": offer.get("condition"),
        }
        for offer in data.get("pricing", [])
    ]
```

Add `"condition": "used"` to the payload to return only used offers.

## Step 7: Scrape bestseller prices by category

To see what's selling and at what price, scrape a bestseller category. Pass the category ID as the `query`:

```python
def get_bestseller_prices(category_id: str, domain: str = "com") -> list[dict]:
    data = scrape("amazon/bestsellers", {"query": category_id, "domain": domain})
    return [
        {
            "rank": item.get("pos"),
            "title": item.get("title"),
            "price": item.get("price"),
            "currency": item.get("currency"),
        }
        for item in data.get("results", [])
    ]
```

You'll find the category ID in the URL of an Amazon bestseller page.

## Step 8: Set the marketplace, location and currency

Amazon prices vary by marketplace and delivery location. The same product can have a different price, stock status and shipping cost depending on where the customer is. You can control this with these parameters:

| Parameter | Example | What it does |
| --- | --- | --- |
| `domain` | `com`, `de`, `co.uk`, `co.jp` | Selects the Amazon marketplace |
| `location` | `10115` | Sets the delivery postal code. It must belong to the selected marketplace |
| `currency` | `EUR` | Reports prices in the selected currency |
| `locale` | `en_US` | Sets the interface language |
| `check_empty_geo` | `true` | Fails the request instead of returning content that ignored your location |

For example, to get German prices delivered to Berlin:

```python
get_product_price_de = scrape(
    "amazon/product",
    {"query": "B0935DN1BN", "domain": "de", "location": "10115"},
)
```

## Step 9: Track price changes over time

A single run shows you the current price. Price tracking needs history: run the scraper on a schedule, store every result with a timestamp, and compare each run with the previous one.

The function below appends results to a CSV file and flags price changes since the last run:

```python
import csv
from datetime import datetime, timezone
from pathlib import Path

HISTORY_FILE = Path("amazon_price_history.csv")
FIELDS = ["scraped_at", "asin", "title", "price", "currency", "stock"]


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
```

How often should you check? Match the monitoring frequency to how fast prices change in your category. Fast-moving categories like electronics may need several checks a day, while daily checks are often enough for slower ones. Use a scheduler like cron to run the script automatically.

## Handling errors and retries

Most requests succeed on the first try, but a reliable price scraper should handle temporary errors. Retry on `408 Request Timeout`, `429 Too Many Requests` and `5xx` errors, with an increasing delay between attempts. Don't retry `400` or `401`: fix the request or the API key instead.

Here's the `scrape()` helper with retry logic added:

```python
RETRY_STATUSES = {408, 429, 500, 502, 503, 504}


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
```

Keep your request rate within your plan's rate limits. See [Troubleshooting](https://developers.oxylabs.io/products/web-api/troubleshooting?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877) for the full list of status codes.

## Scaling up: async jobs and cloud delivery

The examples above are realtime: the result comes back in the response. For large price monitoring projects with thousands of ASINs, use the asynchronous variants instead:

- **Async jobs**: send requests to `/v1/async/scrape/amazon/...`, then collect the results by polling or receive them at a `callback_url`.
- **Batch requests**: submit many queries in one request.
- **Cloud storage delivery**: send results straight to your Amazon S3, Google Cloud Storage or S3-compatible bucket with the `storage` parameter.

See [Delivery modes](https://developers.oxylabs.io/products/web-api/scrape/delivery-modes?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877) for examples.

## The complete code

```python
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
```

Run it with:

```bash
python main.py
```

## Practical use cases

- **Competitor price monitoring:** Track the prices of competing products and get notified when competitors drop prices or launch promotions.
- **Repricing and dynamic pricing:** Feed current prices into your repricing rules to stay competitive in the Buy Box.
- **Price history and trend analysis:** Build historical data to spot seasonal patterns, discount cycles and long-term price trends.
- **Stock availability tracking:** Monitor which products go out of stock and when they come back.
- **Multi-seller and MAP monitoring:** Compare offers from multiple sellers and check that resellers follow your pricing policies.
- **Market and competitive intelligence:** Analyze prices across categories and marketplaces to understand your market position.

## Why choose Oxylabs

- **Dedicated Amazon scrapers:** Get structured product data (prices, sellers, stock, ratings) without writing or maintaining parsers.
- **One API for all Amazon data:** Search results, product pages, seller offers, bestsellers and storefronts through one consistent API.
- **Any marketplace and location:** Choose the Amazon domain, delivery postal code and currency for location-accurate prices.
- **Built to scale:** Move from a few realtime requests to large async jobs, batch requests and cloud storage delivery.
- **JavaScript rendering on demand:** Turn on `run_js` when a page needs it.
- **Developer-friendly tools:** Test requests in the [Web API Playground](https://developers.oxylabs.io/products/web-api/playground?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877) and export ready-to-use code.

## FAQ

### Is it legal to scrape Amazon prices?

Scraping publicly available data, such as product prices, is generally considered legal, but the rules depend on your jurisdiction and how you use the data. Collect only public information, respect rate limits, and get legal advice for your specific use case.

### Can I scrape Amazon prices for free?

You can write your own scraper with free libraries like Requests and Beautiful Soup, but you'll need to maintain the parser whenever Amazon's layout changes and manage request failures yourself. Oxylabs Web API handles this for you. To evaluate it before purchasing, you can request a free trial by submitting an inquiry. Free trials are subject to approval and involve no upfront commitment. See the [Web API page](https://oxylabs.io/products/web-api?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877) for current plans.

### Does Amazon have an official price API?

Amazon offers APIs for its sellers and affiliates, but they come with access requirements and usage limits, and they don't cover all public product data. A web scraper API lets you collect public pricing data from any product page or search result.

### How often do Amazon prices change?

It depends on the product and category. Popular products can change price several times a day due to dynamic pricing, while others stay stable for weeks. Set your monitoring frequency based on how fast prices move in your category.

### Can I scrape prices from Amazon marketplaces outside the US?

Yes. Set the `domain` parameter to the marketplace you need, for example `de`, `co.uk` or `co.jp`, and use `location` for a delivery postal code in that country.

### What other Amazon data can I scrape?

Besides prices, you can scrape product titles, descriptions, ratings, reviews, images, variants, seller information, search results and bestseller rankings.

## Learn more

Looking to scrape other Amazon data? Check out these repositories:

- [Amazon Scraper](https://github.com/oxylabs/amazon-scraper)
- [Amazon ASIN Scraper](https://github.com/oxylabs/amazon-asin-scraper)
- [Handle Amazon CAPTCHA](https://github.com/oxylabs/how-to-handle-amazon-captcha)
- [Scraping Amazon Product Data](https://github.com/oxylabs/how-to-scrape-amazon-product-data)

For a detailed walkthrough, read our blog post on [scraping Amazon prices](https://oxylabs.io/blog/scraping-amazon-prices?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877), and see the [Web API documentation](https://developers.oxylabs.io/products/web-api?utm_source=github&utm_medium=referral&utm_content=how-to-scrape-amazon-prices&groupid=877) for all parameters used in this guide.

## Contact us
If you have any queries about searching and extracting live data from the web, please reach out to us via [support@oxylabs.io](mailto:support@oxylabs.io) or use the live chat in our [homepage](oxylabs.io).
