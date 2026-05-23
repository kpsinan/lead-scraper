import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging
from typing import List, Dict, Optional

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def fetch_html(url: str) -> Optional[BeautifulSoup]:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.content, 'html.parser')
    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to fetch {url}: {e}")
        return None


def get_text_safe(elem, attr=None):
    # just a helper so i'm not repeating this everywhere
    if elem is None:
        return None
    if attr:
        return elem.get(attr, '').strip()
    return elem.get_text(strip=True)


def extract_lead_info(card: BeautifulSoup) -> Dict:
    name_elem = card.find('h2', class_='biz-name')
    email_elem = card.find('a', class_='email-link')
    phone_elem = card.find('span', class_='phone-number')

    # avoid crashes if element doesnt exist
    name = get_text_safe(name_elem) or "-"
    phone = get_text_safe(phone_elem) or ""

    if email_elem:
        email = email_elem.get('href', '').replace('mailto:', '').strip()
    else:
        email = None

    return {
        'Company Name': name,
        'Email': email,
        'Phone Number': phone
    }


def scrape_directory(url: str) -> List[Dict]:
    soup = fetch_html(url)
    if not soup:
        print("couldn't fetch page, bailing out")
        return []

    # selectors will need updating per site
    cards = soup.find_all('div', class_='business-card')

    if not cards:
        logging.warning("No business cards found. Check selectors or anti-bot blocks.")
        return []

    leads = [extract_lead_info(card) for card in cards]
    print(f"got {len(leads)} leads")

    return leads


def save_to_csv(data: List[Dict], filename: str = "leads_export.csv") -> None:
    if not data:
        logging.error("Nothing to save.")
        return

    if len(data) == 0:
        return

    try:
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
        print(f"saved to {filename}")
    except Exception as e:
        logging.error(f"CSV write failed: {e}")


if __name__ == "__main__":
    TARGET_URL = "https://example.com/business-directory"

    print("running scraper...")

    leads = scrape_directory(TARGET_URL)

    if leads:
        time.sleep(2)
        save_to_csv(leads)
    else:
        print("no data, done")