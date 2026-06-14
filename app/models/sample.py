from datetime import datetime
from enum import StrEnum

from sqlalchemy import DateTime, Enum, Float, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class SampleStatus(StrEnum):
    CREATED = "created"
    MEASURED = "measured"
    APPROVED = "approved"
    REJECTED = "rejected"


class Sample(Base):
    __tablename__ = "samples"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    sample_code: Mapped[str] = mapped_column(String(128), nullable=False, unique=True, index=True)
    weight: Mapped[float] = mapped_column(Float, nullable=False)
    operator: Mapped[str] = mapped_column(String(128), nullable=False)
    status: Mapped[SampleStatus] = mapped_column(
        Enum(SampleStatus, values_callable=lambda statuses: [status.value for status in statuses]),
        default=SampleStatus.CREATED,
        nullable=False,
        index=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
