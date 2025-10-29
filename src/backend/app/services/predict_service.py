from sqlalchemy.orm import Session
from ..schemas import predicao_schema, prediction_made_schema
from ..utils import security
from ..utils import exceptions
import psycopg2
from psycopg2.extras import RealDictCursor 
from datetime import datetime, timedelta, timezone
import requests
from fastapi import HTTPException, status
from typing import List, Dict, Any
from sqlalchemy import text
from ..db.models import model_machine as db_models_machine 
from . import prediction_made_service as pms



def get_x_days_for_machine(db: Session, machine_id: int, dias: int = 100) -> List[Dict[str, Any]]:
    try:
        data_inicio = datetime.now() - timedelta(days=dias)
        table_name = f"itu{machine_id}"

        query = text(f"""
            SELECT *
            FROM {table_name}
            WHERE timestamp > :data_inicio
            ORDER BY timestamp DESC
        """)

        resultados = db.execute(query, {"data_inicio": data_inicio}).mappings().all()

        return [dict(row) for row in resultados] if resultados else []

    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Ocorreu um erro ao consultar os dados: {e}"
        )


PREDICTION_API_URL = "http://api-modelo:8005/predict" 


def get_predictions(machine_id: int, db_dw, db, button: bool = False, dias: int = 100):
    try:
        model_machine = (
            db.query(db_models_machine.Model_Machine)
            .filter(
                db_models_machine.Model_Machine.machine_id == machine_id,
                db_models_machine.Model_Machine.activate == True
            )
            .first()
        )

        if not model_machine:
            raise HTTPException(
                status_code=404,
                detail=f"Modelo não encontrado para a máquina {machine_id}"
            )
        
        dados = get_x_days_for_machine(db_dw, model_machine.machine.code, dias=dias)

        if not dados:
            return {"Não há dados para essa bomba"}  

        payload_data = []
        for item in dados:
            ts = item["timestamp"].isoformat() if isinstance(item["timestamp"], datetime) else str(item["timestamp"])

            features = {k: float(v) if v is not None else 0.0 
                        for k, v in item.items() if k != "timestamp"}

            payload_data.append({
                "timestamp": ts,
                "features": features
            })

        payload = {
            "machine_id": str(machine_id),
            "path_model": model_machine.model.path_model,
            "data": payload_data
        }

        response = requests.post(PREDICTION_API_URL, json=payload)

        if response.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"Erro ao chamar a API de predição: {response.text}"
            )

        # now = datetime.now(timezone.utc)
        dt = datetime(2025, 6, 11, 0, 0, tzinfo=timezone.utc)

        future_zeros = [
            p for p in response.json()["predictions"]
            if p["RUL_pred_adj"] == 0 and datetime.fromisoformat(p["timestamp"]) > dt
        ]

        if future_zeros:
            next_zero_ts = datetime.fromisoformat(future_zeros[0]["timestamp"])
            diff_hours = (next_zero_ts - dt).total_seconds() / 3600
        else:
            diff_hours = 0

        x = prediction_made_schema.PredictionMadeCreate(
            button_request = True,
            machine_id = machine_id,
            model_id = model_machine.model_id,
            prediction = diff_hours
        )
        
        predict = pms.create_prediction_made(db, x)

        return predict

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Ocorreu um erro ao processar a predição: {e}"
        )