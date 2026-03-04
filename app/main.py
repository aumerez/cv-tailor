from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.routers import health, cv, tailor

app = FastAPI(title="CV Tailor")

app.include_router(health.router)
app.include_router(cv.router, prefix="/api/v1")
app.include_router(tailor.router, prefix="/api/v1")

app.mount("/", StaticFiles(directory=str(settings.base_dir / "static"), html=True), name="static")
