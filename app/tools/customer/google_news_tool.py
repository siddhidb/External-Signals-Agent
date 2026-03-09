from serpapi import GoogleSearch
import os


SERPAPI_KEY = os.getenv("SERPAPI_KEY")


def run_google_news(company):

    params = {
        "engine": "google_news",
        "q": company,
        "api_key": SERPAPI_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    news = []

    for article in results.get("news_results", []):

        news.append({
            "title": article.get("title"),
            "link": article.get("link"),
            "snippet": article.get("snippet"),
            "source": "google_news"
        })

    return news