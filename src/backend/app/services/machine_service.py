from sqlalchemy.orm import Session
from ..schemas import machine_schema
from ..db.models import machine as machine_model
from ..utils import exceptions

def get_machine_by_id(db: Session, id: int):
    machine = db.query(machine_model.Machine).filter(machine_model.Machine.id == id).first()

    if not machine:
        raise exceptions.MachineNotFoundError()
    
    return machine

def create_machine(db: Session, machine: machine_schema.MachineCreate):
    db_machine = machine_model.Machine(
        location=machine.location,
        contractor=machine.contractor,
        mean_time=machine.mean_time,
        code=machine.code,
        region_id = machine.region_id
    )

    db.add(db_machine)
    db.commit()
    db.refresh(db_machine)
    return db_machine

def get_all_machines(db: Session, user, skip: int = 0, limit: int = 100):
    query = db.query(machine_model.Machine)

    if user.role_id == 1:
        return query.offset(skip).limit(limit).all()

    return (query.filter(machine_model.Machine.region_id == user.region_id).offset(skip).limit(limit).all())

def update_machine(db: Session, machine_data: machine_schema.MachineUpdate, machine_id: int):
    machine = db.query(machine_model.Machine).filter(machine_model.Machine.id == machine_id).first()

    if not machine:
        raise exceptions.MachineNotFoundError()
    
    for field, value in machine_data.dict(exclude_unset=True).items():
        setattr(machine, field, value)
    
    db.commit()
    db.refresh(machine)

    return machine

def delete_machine(db: Session, id: int):
    machine = db.query(machine_model.Machine).filter(machine_model.Machine.id == id).first()

    if not machine:
        raise exceptions.MachineNotFoundError()
    
    db.delete(machine)
    db.commit()
