import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


def run_company_scraper(website):

    visited = set()
    results = []

    try:

        response = requests.get(website, timeout=200)
        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text()

        results.append({
            "title": "homepage",
            "content": text[:20000],
            "source": "website"
        })

        links = []

        for a in soup.find_all("a", href=True):

            link = urljoin(website, a["href"])

            if website in link and link not in visited:

                links.append(link)

        for link in links[:10]:

            try:
                r = requests.get(link, timeout=5)
                s = BeautifulSoup(r.text, "html.parser")

                results.append({
                    "title": link,
                    "content": s.get_text()[:2000],
                    "source": "website"
                })

            except:
                pass

        return results

    except Exception as e:
        print("Website scraper error:", e)
        return []