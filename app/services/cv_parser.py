from pathlib import Path

import pymupdf

from app.models.cv import MasterCVData


def extract_text_from_pdf(pdf_path: Path) -> MasterCVData:
    doc = pymupdf.open(str(pdf_path))
    pages = [page.get_text() for page in doc]
    doc.close()
    return MasterCVData(
        filename=pdf_path.name,
        text="\n\n".join(pages),
        page_count=len(pages),
    )
