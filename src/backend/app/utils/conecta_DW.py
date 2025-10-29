import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session


load_dotenv()
DB_USER = os.getenv("DB_USER_DW")
DB_PASS = os.getenv("DB_PASS_DW")
DB_HOST = os.getenv("DB_HOST_DW")  
DB_PORT = os.getenv("DB_PORT_DW")   
DB_NAME = os.getenv("DB_NAME_DW")  
    


DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency para FastAPI
def get_db_connection() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
