from concurrent.futures import ThreadPoolExecutor

from app.tools.customer.linkedin_tool import run_linkedin_tool
from app.tools.customer.google_news_tool import run_google_news
from app.tools.customer.google_search_tool import run_google_search
from app.tools.customer.company_scraper import run_company_scraper


def run_customer_signal_pipeline(company, website):

    with ThreadPoolExecutor(max_workers=4) as executor:

        linkedin_future = executor.submit(run_linkedin_tool, company)
        news_future = executor.submit(run_google_news, company)
        search_future = executor.submit(run_google_search, company)
        website_future = executor.submit(run_company_scraper, website)

        raw_data = {
            "linkedin": linkedin_future.result(),
            "news": news_future.result(),
            "search": search_future.result(),
            "website": website_future.result()
        }

    return raw_data