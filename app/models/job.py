from pydantic import BaseModel


class JobRequirements(BaseModel):
    job_title: str
    company_name: str
    seniority_level: str
    role_focus: str
    required_skills: list[str]
    preferred_skills: list[str]
    keywords: list[str]
    experience_years: str
    key_responsibilities: list[str]
    culture_notes: str
