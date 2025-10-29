from sqlalchemy.orm import Session
from ..schemas import maintenance_schema
from ..utils import security
from ..db.models import maintenance as maintenance_model, machine as machine_model
from ..utils import exceptions

def get_maintenance_by_id(db: Session, id: int):
    return db.query(maintenance_model.Maintenance).filter(maintenance_model.Maintenance.id == id).first()

def get_all_maintenances(db: Session, skip: int=0, limit: int=100):
    return db.query(maintenance_model.Maintenance).offset(skip).limit(limit).all()

def create_maintenance(db: Session, maintenance: maintenance_schema.MaintenanceCreate):
    db_machine = db.query(machine_model.Machine).filter(machine_model.Machine.id == maintenance.machine_id).first()
    if not db_machine:
        raise exceptions.MachineNotFoundError(f"Machine with id {maintenance.machine_id} not found")
    
    db_maintenance = maintenance_model.Maintenance(
        timestamp=maintenance.timestamp,
        machine_id=maintenance.machine_id,
        note=maintenance.note
    )
    db.add(db_maintenance)
    db.commit()
    db.refresh(db_maintenance)
    return db_maintenance

def update_maintenance(db: Session, maintenance_data: maintenance_schema.MaintenanceUpdate, id: int):
    maintenance = db.query(maintenance_model.Maintenance).filter(maintenance_model.Maintenance.id == id).first()

    if not maintenance:
        raise exceptions.MaintenanceNotFoundError()
    
    for field, value in maintenance_data.dict(exclude_unset=True).items():
        setattr(maintenance, field, value)

    db.commit()
    db.refresh(maintenance)

    return maintenance

def delete_maintenance(db: Session, id: int):
    maintenance = db.query(maintenance_model.Maintenance).filter(maintenance_model.Maintenance.id == id).first()

    if not maintenance:
        raise exceptions.MaintenanceNotFoundError()
    
    db.delete(maintenance)
    db.commit()