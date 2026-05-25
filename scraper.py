import requests
from bs4 import BeautifulSoup
from datetime import datetime


def scrape_url(url: str) -> str:
    """Visit a URL and return its clean text content."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)
        lines = [line.strip() for line in text.splitlines() if len(line.strip()) > 30]
        clean_text = "\n".join(lines[:300])

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        return f"SOURCE: {url}\nSCRAPED AT: {timestamp}\n\n{clean_text}"

    except Exception as e:
        print(f"[Scraper] Error scraping {url}: {e}")
        return None