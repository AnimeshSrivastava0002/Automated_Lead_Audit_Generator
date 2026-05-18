import requests
from bs4 import BeautifulSoup

def scrape_website(url):

    try:

        if not url.startswith("http"):
            url = "https://" + url

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            )
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=15,
            allow_redirects=True
        )

        print("STATUS CODE:", response.status_code)
        print("FINAL URL:", response.url)

        soup = BeautifulSoup(response.text, "html.parser")

        # TITLE
        title = "No title found"

        if soup.title and soup.title.string:
            title = soup.title.string.strip()

        # META DESCRIPTION
        description = "No description found"

        meta = soup.find(
            "meta",
            attrs={"name": "description"}
        )

        if meta and meta.get("content"):
            description = meta["content"].strip()

        # HEADINGS
        headings = []

        for tag in soup.find_all(["h1", "h2"]):

            text = tag.get_text(strip=True)

            if text and len(text) > 2:
                headings.append(text)

        return {
            "title": title,
            "description": description,
            "headings": headings[:10]
        }

    except Exception as e:

        print("SCRAPING ERROR:", e)

        return {
            "title": "",
            "description": "",
            "headings": []
        }