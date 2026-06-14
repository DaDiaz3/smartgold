from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.sample import SummaryReport
from app.services.samples import get_summary_report

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/summary", response_model=SummaryReport)
def get_summary_endpoint(db: Annotated[Session, Depends(get_db)]) -> SummaryReport:
    return get_summary_report(db)
