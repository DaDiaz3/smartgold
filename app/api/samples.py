from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.sample import SampleCreate, SampleRead, SampleStatusUpdate
from app.services.samples import create_sample, get_sample, get_samples, update_sample_status

router = APIRouter(prefix="/samples", tags=["samples"])


@router.post("", response_model=SampleRead, status_code=status.HTTP_201_CREATED)
def create_sample_endpoint(payload: SampleCreate, db: Annotated[Session, Depends(get_db)]) -> SampleRead:
    try:
        return create_sample(db, payload)
    except IntegrityError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Sample with this code already exists",
        ) from exc


@router.get("", response_model=list[SampleRead])
def list_samples_endpoint(
    db: Annotated[Session, Depends(get_db)],
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
) -> list[SampleRead]:
    return get_samples(db, skip=skip, limit=limit)


@router.get("/{sample_id}", response_model=SampleRead)
def get_sample_endpoint(sample_id: int, db: Annotated[Session, Depends(get_db)]) -> SampleRead:
    sample = get_sample(db, sample_id)
    if sample is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sample not found")
    return sample


@router.patch("/{sample_id}/status", response_model=SampleRead)
def update_sample_status_endpoint(
    sample_id: int,
    payload: SampleStatusUpdate,
    db: Annotated[Session, Depends(get_db)],
) -> SampleRead:
    sample = get_sample(db, sample_id)
    if sample is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sample not found")
    return update_sample_status(db, sample, payload.status)
