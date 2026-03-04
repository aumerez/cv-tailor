from pydantic import BaseModel


class MasterCVData(BaseModel):
    filename: str
    text: str
    page_count: int


class TailoredCV(BaseModel):
    markdown: str
    notes: str
