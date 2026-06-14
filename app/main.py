from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI

from app.api import reports, samples
from app.core.config import get_settings
from app.core.logging import configure_logging, logger
from app.db.base import Base
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    configure_logging()
    Base.metadata.create_all(bind=engine)
    logger.info("Application started")
    yield
    logger.info("Application stopped")


settings = get_settings()

app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)
app.include_router(samples.router)
app.include_router(reports.router)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
