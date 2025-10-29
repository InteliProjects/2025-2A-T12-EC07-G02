from fastapi import FastAPI, HTTPException
import os
from datetime import datetime, timedelta
import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor 

load_dotenv()
DB_USER = os.getenv("DB_USER_DW")
DB_PASS = os.getenv("DB_PASS_DW")
DB_HOST = os.getenv("DB_HOST_LOCAL")  
DB_PORT = os.getenv("DB_PORT_LOCAL")   
DB_NAME = os.getenv("DB_NAME_DW")   


app = FastAPI(
    title="API Teste de comunicação com Datawarehouse",
    version="1.0.0",
)

def get_db_connection():
    try:
        conn = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            host=DB_HOST,
            port=DB_PORT
        )
        return conn
    except psycopg2.OperationalError as e:
        raise HTTPException(status_code=500, detail=f"Não foi possível conectar ao banco de dados: {e}")

@app.get("/metricas/ultimos-dias/")
async def get_recent_metrics(dias: int = 25):

    conn = None
    try:
        conn = get_db_connection()

        cur = conn.cursor(cursor_factory=RealDictCursor)

        data_inicio = datetime.now() - timedelta(days=dias)

        query = """
            SELECT timestamp, resource, value
            FROM itu693
            WHERE timestamp > %s
            ORDER BY timestamp DESC;
        """
        
        cur.execute(query, (data_inicio,))
        resultados = cur.fetchall()
        
        cur.close()

        if not resultados:
            return {"message": f"Nenhum dado encontrado nos últimos {dias} dias."}
            
        return resultados

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ocorreu um erro ao consultar os dados: {e}")

    finally:
        if conn is not None:
            conn.close()