from serpapi import GoogleSearch
import os


SERPAPI_KEY = os.getenv("SERPAPI_KEY")


def run_google_search(company):

    params = {
        "engine": "google",
        "q": company,
        "num": 20,
        "api_key": SERPAPI_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    data = []

    for result in results.get("organic_results", []):

        data.append({
            "title": result.get("title"),
            "link": result.get("link"),
            "snippet": result.get("snippet"),
            "source": "google_search"
        })

    return data