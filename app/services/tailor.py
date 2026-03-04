from app.models.cv import TailoredCV
from app.models.job import JobRequirements
from app.prompts.tailor_cv import SYSTEM
from app.services.claude import chat_json


async def tailor_cv(cv_text: str, job_reqs: JobRequirements) -> TailoredCV:
    user_msg = f"""## Master CV Text
{cv_text}

## Job Analysis
- Job Title: {job_reqs.job_title}
- Company: {job_reqs.company_name}
- Seniority: {job_reqs.seniority_level}
- Role Focus: {job_reqs.role_focus}
- Required Skills: {', '.join(job_reqs.required_skills)}
- Preferred Skills: {', '.join(job_reqs.preferred_skills)}
- Keywords: {', '.join(job_reqs.keywords)}
- Experience: {job_reqs.experience_years}
- Key Responsibilities: {'; '.join(job_reqs.key_responsibilities)}
- Culture Notes: {job_reqs.culture_notes}

Tailor the CV for this role. Remember: NEVER fabricate — only reorder, rephrase, and emphasize."""

    data = await chat_json(SYSTEM, user_msg, max_tokens=8192)
    return TailoredCV(**data)
