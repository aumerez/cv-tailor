import json

from fastapi import APIRouter, UploadFile, HTTPException

from app.config import settings
from app.services.cv_parser import extract_text_from_pdf

router = APIRouter(tags=["cv"])

PDF_PATH = settings.master_cv_dir / "master.pdf"
DATA_PATH = settings.master_cv_dir / "master.json"


@router.post("/upload-cv")
async def upload_cv(file: UploadFile):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Only PDF files are accepted")

    content = await file.read()
    PDF_PATH.write_bytes(content)

    try:
        cv_data = extract_text_from_pdf(PDF_PATH)
    except Exception as e:
        PDF_PATH.unlink(missing_ok=True)
        raise HTTPException(400, f"Failed to parse PDF: {e}")

    DATA_PATH.write_text(cv_data.model_dump_json(indent=2))
    return {
        "message": "CV uploaded",
        "filename": file.filename,
        "page_count": cv_data.page_count,
        "text_length": len(cv_data.text),
    }


@router.get("/cv-status")
async def cv_status():
    if DATA_PATH.exists():
        data = json.loads(DATA_PATH.read_text())
        return {
            "uploaded": True,
            "filename": data["filename"],
            "page_count": data["page_count"],
            "text_length": len(data["text"]),
        }
    return {"uploaded": False}


@router.delete("/cv")
async def delete_cv():
    PDF_PATH.unlink(missing_ok=True)
    DATA_PATH.unlink(missing_ok=True)
    return {"message": "CV deleted"}
