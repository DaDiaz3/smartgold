from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.sample import Sample, SampleStatus
from app.schemas.sample import SampleCreate


def create_sample(db: Session, payload: SampleCreate) -> Sample:
    sample = Sample(
        sample_code=payload.sample_code.strip(),
        weight=payload.weight,
        operator=payload.operator.strip(),
        status=SampleStatus.CREATED,
    )
    db.add(sample)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(sample)
    return sample


def get_samples(db: Session, skip: int = 0, limit: int = 100) -> list[Sample]:
    statement = select(Sample).order_by(Sample.id).offset(skip).limit(limit)
    return list(db.scalars(statement).all())


def get_sample(db: Session, sample_id: int) -> Sample | None:
    return db.get(Sample, sample_id)


def update_sample_status(db: Session, sample: Sample, status: SampleStatus) -> Sample:
    sample.status = status
    db.add(sample)
    db.commit()
    db.refresh(sample)
    return sample


def get_summary_report(db: Session) -> dict[str, object]:
    aggregate_statement = select(
        func.count(Sample.id),
        func.avg(Sample.weight),
        func.min(Sample.weight),
        func.max(Sample.weight),
    )
    total_count, average_weight, min_weight, max_weight = db.execute(aggregate_statement).one()

    status_counts = {status: 0 for status in SampleStatus}
    status_statement = select(Sample.status, func.count(Sample.id)).group_by(Sample.status)
    for status, count in db.execute(status_statement).all():
        status_counts[status] = count

    return {
        "total_count": total_count,
        "average_weight": average_weight,
        "min_weight": min_weight,
        "max_weight": max_weight,
        "count_by_status": status_counts,
    }
