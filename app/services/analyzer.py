from app.models.job import JobRequirements
from app.prompts.analyze_job import SYSTEM
from app.services.claude import chat_json


async def analyze_job(
    job_description: str,
    job_page_text: str = "",
    company_page_text: str = "",
    linkedin_text: str = "",
) -> JobRequirements:
    parts = [f"## Job Description\n{job_description}"]
    if job_page_text:
        parts.append(f"## Scraped Job Posting Page\n{job_page_text[:5000]}")
    if company_page_text:
        parts.append(f"## Company Website Text\n{company_page_text[:5000]}")
    if linkedin_text:
        parts.append(f"## LinkedIn Page Text\n{linkedin_text[:3000]}")

    user_msg = "\n\n".join(parts)
    data = await chat_json(SYSTEM, user_msg)
    return JobRequirements(**data)
