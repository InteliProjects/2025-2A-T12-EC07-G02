from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from contextlib import asynccontextmanager

from .db import database, models
from .api.config import router as api_router
from .db.models import role, user, daily_time, machine, maintenance, model, prediction_made, model_machine, regions as Regions
from .db.database import Base, engine
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.services import predict_service as ps
from .utils import conecta_DW
from .db.models.user import User as user_model
from .utils import security



Base.metadata.create_all(bind=engine)


# Criando role padrão
def create_default_roles():
    db: Session = database.SessionLocal()
    try:
        admin_role = db.query(role.Role).filter(role.Role.role == "admin").first()
        if not admin_role:
            db.add(role.Role(role="admin"))
        
        user_role = db.query(role.Role).filter(role.Role.role == "user").first()
        if not user_role:
            db.add(role.Role(role="user"))
            
        db.commit()
    finally:
        db.close()

def create_default_admin_user():
    db: Session = database.SessionLocal()
    try:
        admin_user = user_model(
            name="Administrador Padrão",
            email="admin@teste.com",
            hashed_password=security.get_password_hash("123123"),
            role_id=1,
            region_id=1,
            is_temp_password=True
        )

        db.add(admin_user)
        db.commit()
        print("✅ Usuário admin padrão criado com sucesso!")

    except Exception as e:
        print(f"⚠️ Erro ao criar usuário admin padrão: {e}")
        db.rollback()
    finally:
        db.close()

def create_default_regions():
    db: Session = database.SessionLocal()
    try:
        regions = [
            "Norte",
            "Nordeste",
            "Centro-Oeste",
            "Sudeste",
            "Sul"
        ]

        for region_name in regions:
            print(f'procurando {region_name}')
            existing_region = db.query(Regions.Region).filter(Regions.Region.region == region_name).first()
            if not existing_region:
                db.add(Regions.Region(region=region_name))
                print(f"✅ Região adicionada: {region_name}")

        db.commit()
        print("🌎 Regiões padrão criadas com sucesso!")

    except Exception as e:
        print(f"⚠️ Erro ao criar regiões padrão: {e}")
        db.rollback()
    finally:
        db.close()

scheduler = None 

# Worker job
def prediction_worker():
    db: Session = database.SessionLocal() 
    db_dw_gen = conecta_DW.get_db_connection()
    db_dw = next(db_dw_gen)  
    try:
        teste = ps.get_predictions(693, db_dw=db_dw, db=db, button=False)
        print(teste)
    finally:
        db.close()
        # fecha o generator do DW
        try:
            next(db_dw_gen)
        except StopIteration:
            pass




@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Iniciando a aplicação e criando roles, regiões e user admin padrão...")
    create_default_roles()
    create_default_regions()
    create_default_admin_user()

    scheduler = AsyncIOScheduler()
    scheduler.add_job(prediction_worker, "interval", hours=6)
    scheduler.start()
    print("Worker inicializado")

    yield
    print("Encerrando a aplicação...")
    scheduler.shutdown()


app = FastAPI(
    title="API do Grupo DataPumps",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Inclui as rotas 
app.include_router(api_router, prefix="/api")