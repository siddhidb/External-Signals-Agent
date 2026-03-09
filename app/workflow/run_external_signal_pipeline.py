from app.orchestrator.customer_signal_orchestrator import run_customer_signal_pipeline
from app.signals.signal_extractor import extract_signals
from app.formatters.json_formatter import format_output


def run_pipeline(context):

    company = context["company"]
    website = context["website"]

    raw_data = run_customer_signal_pipeline(company, website)

    signals = extract_signals(raw_data, company)

    output = format_output(company, signals)

    return output