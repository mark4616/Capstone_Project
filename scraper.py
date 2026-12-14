import requests
from bs4 import BeautifulSoup

from database import CountryDatabaseManager

SOURCE_URL = "https://www.scrapethissite.com/pages/simple/"
COUNTRY_LIMIT = 20


def _parse_number(text: str, cast):
    return cast(float(text.replace(",", "").strip()))


def scrape_countries(limit: int = COUNTRY_LIMIT) -> list[dict]:
    response = requests.get(SOURCE_URL, timeout=30)
    response.raise_for_status()
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    countries = []
    for block in soup.select("div.country"):
        if len(countries) >= limit:
            break
        name = block.select_one("h3.country-name").get_text(strip=True)
        countries.append({
            "name": name,
            "capital": block.select_one("span.country-capital").get_text(strip=True),
            "population": _parse_number(block.select_one("span.country-population").get_text(), int),
            "area": _parse_number(block.select_one("span.country-area").get_text(), float),
        })
    return countries


if __name__ == "__main__":
    manager = CountryDatabaseManager()
    manager.create_table()
    for country in scrape_countries():
        manager.upsert(country)
    print(f"Stored {len(manager.read_all())} countries in {manager.db_path}")
