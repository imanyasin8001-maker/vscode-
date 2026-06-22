import 
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://example.com/feed-mills-pakistan"  # 🔴 replace with real directory URL

headers = {
    "User-Agent": "Mozilla/5.0"
}

results = []

def scrape_page(url):
    response = request.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # 🔴 CHANGE THESE SELECTORS BASED ON WEBSITE STRUCTURE
    mills = soup.select(".business-card")  

    for mill in mills:
        name = mill.select_one(".business-name")
        address = mill.select_one(".business-address")
        phone = mill.select_one(".business-phone")
        email = mill.select_one(".business-email")

        results.append({
            "Name": name.text.strip() if name else None,
            "Address": address.text.strip() if address else None,
            "Phone": phone.text.strip() if phone else None,
            "Email": email.text.strip() if email else None
        })

    # Pagination (optional)
    next_page = soup.select_one("a.next")
    if next_page:
        time.sleep(2)
        scrape_page(next_page["href"])

scrape_page(BASE_URL)

df = pd.DataFrame(results)
df.to_csv("pakistan_feed_mills.csv", index=False)

print(f"Saved {len(df)} feed mills")



