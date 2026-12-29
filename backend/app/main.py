from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="An open-source Retrieval-Augmented Generation platform.",
    debug=settings.debug,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.include_router(
    api_router,
    prefix=settings.api_v1_prefix,
)


@app.get("/", tags=["Root"])
async def root() -> dict[str, str]:
    """Return basic API information."""
    return {
        "application": settings.app_name,
        "message": "Welcome to OpenRAG API.",
        "docs": "/docs",
    }
