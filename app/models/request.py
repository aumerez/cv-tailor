from pydantic import BaseModel


class TailorRequest(BaseModel):
    job_description: str
    job_url: str = ""
    company_url: str = ""
    linkedin_url: str = ""


class TailorResponse(BaseModel):
    markdown: str
    notes: str
    pdf_filename: str
