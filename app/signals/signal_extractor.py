import json
from app.llm.groq_client import run_groq


def extract_signals(raw_data, company):

    text_data = str(raw_data)

    prompt = f"""
You are an external signals intelligence system.

Extract business signals for company: {company}

Return JSON in this structure:

{{
 "customer_signals": {{
   "expansion_signals": {{
     "new_offices": [],
     "global_footprint": [],
     "hiring_announcements": [],
     "employee_growth_estimate_percent": null,
     "new_departments": [],
     "source": ""
   }},
   "investment_and_ma_activity": {{
     "investment_rounds": [],
     "acquisitions": [],
     "mergers": []
   }},
   "media_mentions": {{
     "press_releases": [],
     "major_news_mentions": [],
     "partnership_announcements": [],
     "product_launches": []
   }},
   "digital_footprint": {{
     "linkedin_activity_summary": "",
     "twitter_activity_summary": "",
     "recent_topics_discussed": [],
     "technology_focus_signals": []
   }}
 }}
}}

DATA:
{text_data}
"""

    response = run_groq(prompt)

    try:
        return json.loads(response)
    except:
        return {}