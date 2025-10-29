from sqlalchemy.orm import Session
from ..schemas import model_machine_schema
from ..db.models import model_machine as db_models_machine 

def get_model_machine(db: Session, filters: model_machine_schema.ModelMachineGet):
    filtros = filters.dict(exclude_none=True)
    query = db.query(db_models_machine.Model_Machine).filter_by(**filtros)
    return query.all()

def get_all_model_machine(db: Session, skip: int = 0, limit: int = 100):
    return db.query(db_models_machine.Model_Machine).offset(skip).limit(limit).all()


def create_model_machine(db: Session, model_machine: model_machine_schema.ModelMachineBase):
    deactivate_query = db.query(db_models_machine.Model_Machine).filter(db_models_machine.Model_Machine.machine_id == model_machine.machine_id, db_models_machine.Model_Machine.activate == True).first()

    if deactivate_query:
        deactivate_query.activate = False
        db.commit()

    db_model_machine = db_models_machine.Model_Machine(
        machine_id=model_machine.machine_id,
        model_id=model_machine.model_id,
        activate=model_machine.activate
    )

    db.add(db_model_machine)
    db.commit()
    db.refresh(db_model_machine)
    return db_model_machine