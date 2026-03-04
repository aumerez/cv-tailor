import asyncio
import json
import uuid
from datetime import datetime

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.config import settings
from app.models.cv import MasterCVData
from app.models.request import TailorRequest, TailorResponse
from app.services.scraper import scrape_url
from app.services.analyzer import analyze_job
from app.services.tailor import tailor_cv
from app.services.pdf_generator import generate_pdf

router = APIRouter(tags=["tailor"])

DATA_PATH = settings.master_cv_dir / "master.json"


def _load_cv() -> MasterCVData:
    if not DATA_PATH.exists():
        raise HTTPException(400, "No master CV uploaded. Please upload your CV first.")
    return MasterCVData(**json.loads(DATA_PATH.read_text()))


@router.post("/tailor", response_model=TailorResponse)
async def run_tailor(req: TailorRequest):
    cv_data = _load_cv()

    if not req.job_description.strip():
        raise HTTPException(400, "Job description is required.")

    # Scrape URLs in parallel
    job_text, company_text, linkedin_text = await asyncio.gather(
        scrape_url(req.job_url),
        scrape_url(req.company_url),
        scrape_url(req.linkedin_url),
    )

    # Pass 1: Analyze job
    job_reqs = await analyze_job(
        job_description=req.job_description,
        job_page_text=job_text,
        company_page_text=company_text,
        linkedin_text=linkedin_text,
    )

    # Pass 2: Tailor CV
    tailored = await tailor_cv(cv_data.text, job_reqs)

    # Generate PDF
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = job_reqs.company_name.lower().replace(" ", "_")[:20]
    filename = f"cv_{slug}_{timestamp}.pdf"
    md_filename = filename.replace(".pdf", ".md")

    pdf_path = settings.output_dir / filename
    md_path = settings.output_dir / md_filename

    generate_pdf(tailored.markdown, pdf_path)
    md_path.write_text(tailored.markdown, encoding="utf-8")

    return TailorResponse(
        markdown=tailored.markdown,
        notes=tailored.notes,
        pdf_filename=filename,
    )


@router.get("/result/{filename}")
async def download_result(filename: str):
    # Prevent path traversal
    if "/" in filename or "\\" in filename or ".." in filename:
        raise HTTPException(400, "Invalid filename")

    path = settings.output_dir / filename
    if not path.exists():
        raise HTTPException(404, "File not found")

    media_type = "application/pdf" if filename.endswith(".pdf") else "text/markdown"
    return FileResponse(path, media_type=media_type, filename=filename)
