import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


def fetch_top_headlines(url: str, limit: int = 5) -> list[tuple[str, str]]:
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    section = soup.select_one(
        'div[data-testid="wyoming-card-grid"]'
        '[data-analytics_subgroup_name="Technology"]'
    )
    scope = section if section else soup
    links = scope.select('a[data-testid="internal-link"]')

    headlines = []
    seen = set()

    for a in links:
        title_element = a.select_one('h2[data-testid="card-headline"]')
        title = (
            " ".join(title_element.get_text().split())
            if title_element
            else ""
        )
        href = (a.get("href") or "").strip()
        if not title or len(title) < 15 or title in seen:
            continue
        seen.add(title)
        headlines.append((title, href))
        if len(headlines) == limit:
            break

    return headlines


def main() -> None:
    try:
        headlines = fetch_top_headlines(URL, limit=5)
    except requests.RequestException as exc:
        print(f"Failed to fetch headlines: {exc}")
        return

    if not headlines:
        print("No headlines found. The selector may need adjustment or the page may use client-side rendering.")
        return

    print("Top 5 BBC Technology Headlines:\n")
    for i, (title, href) in enumerate(headlines, start=1):
        print(f"{i}. {title}")
        #if href:
            #print(f"   {href}")


if __name__ == "__main__":
    main()