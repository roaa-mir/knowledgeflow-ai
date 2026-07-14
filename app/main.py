from fastapi import FastAPI

from app.api.routes import router
from app.core.settings import settings

app = FastAPI(
    title=settings.app_name,
    description="Enterprise AI Knowledge Platform",
    version=settings.app_version,
)

app.include_router(router)