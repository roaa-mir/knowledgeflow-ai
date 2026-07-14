from fastapi import APIRouter

from app.core.settings import settings

router = APIRouter()


@router.get("/")
def root() -> dict[str, str]:
    return {
        "message": f"Welcome to {settings.app_name}"
    }