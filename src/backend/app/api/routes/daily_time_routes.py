from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ...db import database
from ...schemas import daily_time_schema
from ...services import daily_time_service
from ...utils import exceptions, security


router = APIRouter()


@router.get("/all", response_model=List[daily_time_schema.DailyTimePublic])
def read_daily_times(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):
    return daily_time_service.get_all_daily_times(db, skip=skip, limit=limit)


@router.get("/{id}", response_model=daily_time_schema.DailyTimePublic)
def read_daily_time(
    id: int, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    record = daily_time_service.get_daily_time_by_id(db, id=id)
    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"DailyTime {id} não encontrado")
    return record


@router.post("/add", response_model=daily_time_schema.DailyTimeCreate, status_code=status.HTTP_201_CREATED)
def add_daily_time(
    payload: daily_time_schema.DailyTimeCreate, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    try:
        return daily_time_service.create_daily_time(db=db, payload=payload)
    except exceptions.MachineNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put("/{id}", response_model=daily_time_schema.DailyTimePublic)
def update_daily_time(
    daily_time_data: daily_time_schema.DailyTimeUpdate, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    try:
        return daily_time_service.update_daily_time(db, daily_time_data)
    except exceptions.DailyTimeNotFoundError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="DailyTime não encontrado")


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_daily_time(
    id: int, 
    db: Session = Depends(database.get_db),
    login = Depends(security.get_current_user)
):

    try:
        daily_time_service.delete_daily_time(db, id)
        return None
    except exceptions.DailyTimeNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


