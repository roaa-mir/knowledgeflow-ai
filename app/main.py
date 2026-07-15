from fastapi import FastAPI

from app.api.documents import router as documents_router
from app.api.routes import router as root_router
from app.core.settings import settings

app = FastAPI(
    title=settings.app_name,
    description="Enterprise AI Knowledge Platform",
    version=settings.app_version,
)

app.include_router(root_router)
app.include_router(documents_router)