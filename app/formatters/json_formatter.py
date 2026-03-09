from datetime import datetime


def format_output(company, customer_signals):

    return {
        "company": company,
        "analyzed_at": datetime.utcnow().isoformat(),

        "layer_1_external_signals": {
            "industry_trends": {
                "sector": None,
                "growth_patterns": []
            },
            "regulatory_changes": [],
            "technology_adoption_rates": []
        },

        "customer_signals": customer_signals.get("customer_signals", {}),

        "macro_factors": {
            "economic_indicators": {
                "inflation_rate": None,
                "interest_rate": None,
                "tariffs": [],
                "global_conflicts": [],
                "market_sentiment": "neutral"
            },
            "industry_disruptions": [],
            "geopolitical_events": []
        },

        "signal_summary": {
            "overall_market_direction": "neutral",
            "key_opportunities": [],
            "key_risks": [],
            "recommended_focus_areas": []
        },

        "data_confidence": {
            "overall": 0.5,
            "notes": ""
        }
    }