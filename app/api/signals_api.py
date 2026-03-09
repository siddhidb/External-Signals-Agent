from fastapi import APIRouter
from app.context.context_builder import build_context
from app.workflow.run_external_signal_pipeline import run_pipeline
from app.models.request_model import CompanyRequest

router = APIRouter(prefix="/signals", tags=["signals"])


@router.post("/analyze")
def analyze_company(data: CompanyRequest):

    company = data.company
    website = data.website

    context = build_context(company, website)

    result = run_pipeline(context)

    return result