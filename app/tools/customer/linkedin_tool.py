import requests
import os


APIFY_TOKEN = os.getenv("APIFY_TOKEN")


def run_linkedin_tool(company):

    url = "https://api.apify.com/v2/acts/apify~linkedin-company-scraper/run-sync-get-dataset-items"

    params = {
        "token": APIFY_TOKEN
    }

    payload = {
        "companyName": company
    }

    try:
        response = requests.post(url, params=params, json=payload)
        data = response.json()

        results = []

        for item in data:
            results.append({
                "title": item.get("name"),
                "description": item.get("description"),
                "source": "linkedin"
            })

        return results

    except Exception as e:
        print("LinkedIn tool error:", e)
        return []