from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.models.sample import SampleStatus


class SampleCreate(BaseModel):
    sample_code: str = Field(..., min_length=1)
    weight: float = Field(..., gt=0)
    operator: str = Field(..., min_length=1)

    @field_validator("sample_code", "operator")
    @classmethod
    def validate_not_blank(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("Field cannot be empty")
        return stripped


class SampleStatusUpdate(BaseModel):
    status: SampleStatus


class SampleRead(BaseModel):
    id: int
    sample_code: str
    weight: float
    operator: str
    status: SampleStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SummaryReport(BaseModel):
    total_count: int
    average_weight: float | None
    min_weight: float | None
    max_weight: float | None
    count_by_status: dict[SampleStatus, int]
