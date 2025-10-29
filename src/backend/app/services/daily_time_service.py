from sqlalchemy.orm import Session
from ..schemas import daily_time_schema
from ..db.models import daily_time as daily_time_model, machine as machine_model
from ..utils import exceptions
from datetime import timezone


def get_daily_time_by_id(db: Session, id: int):
    return db.query(daily_time_model.DailyTime).filter(daily_time_model.DailyTime.id == id).first()


def get_all_daily_times(db: Session, skip: int = 0, limit: int = 100):
    return db.query(daily_time_model.DailyTime).offset(skip).limit(limit).all()


def create_daily_time(db: Session, payload: daily_time_schema.DailyTimeCreate):
    db_machine = db.query(machine_model.Machine).filter(machine_model.Machine.id == payload.machine_id).first()
    if not db_machine:
        raise exceptions.MachineNotFoundError(f"Machine with id {payload.machine_id} not found")

    usage_time = None
    if payload.end_timestamp:
        usage_time = (payload.end_timestamp - payload.start_timestamp).total_seconds()

    db_daily_time = daily_time_model.DailyTime(
        start_timestamp=payload.start_timestamp,
        end_timestamp=payload.end_timestamp,
        usage_time=usage_time,
        machine_id=payload.machine_id,
    )
    db.add(db_daily_time)
    db.commit()
    db.refresh(db_daily_time)
    return db_daily_time


def update_daily_time(db: Session, daily_time_data: daily_time_schema.DailyTimeUpdate):
    record = db.query(daily_time_model.DailyTime).filter(daily_time_model.DailyTime.machine_id == daily_time_data.machine_id).first()
    if not record:
        raise exceptions.DailyTimeNotFoundError()

    if daily_time_data.end_timestamp:
        record.end_timestamp = daily_time_data.end_timestamp

        start_ts = record.start_timestamp
        end_ts = record.end_timestamp

        if start_ts.tzinfo is None:
            start_ts = start_ts.replace(tzinfo=timezone.utc)
        else:
            start_ts = start_ts.astimezone(timezone.utc)

        if end_ts.tzinfo is None:
            end_ts = end_ts.replace(tzinfo=timezone.utc)
        else:
            end_ts = end_ts.astimezone(timezone.utc)

        record.usage_time = round((end_ts - start_ts).total_seconds() / 3600)


    db.commit()
    db.refresh(record)
    return record


def delete_daily_time(db: Session, id: int):
    record = db.query(daily_time_model.DailyTime).filter(daily_time_model.DailyTime.id == id).first()
    if not record:
        raise exceptions.DailyTimeNotFoundError()

    db.delete(record)
    db.commit()


