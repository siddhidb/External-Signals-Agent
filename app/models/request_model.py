from pydantic import BaseModel


class CompanyRequest(BaseModel):
    company: str
    website: str