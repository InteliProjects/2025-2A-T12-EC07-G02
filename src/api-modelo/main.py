import os
import numpy as np
import pandas as pd
import xgboost as xgb
from tensorflow.keras.models import load_model
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict
from supabase import create_client

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

BUCKET_NAME = "pump-models"
CACHE_DIR = "./models_cache"
os.makedirs(CACHE_DIR, exist_ok=True)

app = FastAPI(title="API de Modelos Escalável", version="1.1")

class DataPoint(BaseModel):
    timestamp: str
    features: Dict[str, float]  

class PredictionRequest(BaseModel):
    machine_id: str
    path_model: str
    data: List[DataPoint]


def get_or_download_model(path_model: str) -> str:
    cache_path = os.path.join(CACHE_DIR, os.path.basename(path_model))

    if not os.path.exists(cache_path):
        res = supabase.storage.from_(BUCKET_NAME).download(path_model)

        if not res:
            raise HTTPException(404, f"Modelo não encontrado no bucket: {path_model}")

        with open(cache_path, "wb") as f:
            f.write(res)
    else:
        print(f"Usando cache local: {cache_path}")

    return cache_path


@app.post("/predict")
async def predict(request: PredictionRequest):
    try:
        df = pd.DataFrame([
            {"timestamp": d.timestamp, **d.features} for d in request.data
        ])
    except Exception as e:
        raise HTTPException(400, f"Erro ao montar DataFrame: {e}")
    
    EXPECTED_COLUMNS = [
        "Auto", "Bat_V", "Char_V", "Cool_T", "EngRT_H", "Eng_RPM", "Fuel_Con",
        "Fuel_L", "Man", "Oil_L", "Oil_P", "Recalque", "Starts_N", "Stop", "Succao",
        "hora", "minuto", "segundo", "dia", "dia_da_semana", "dia_do_ano",
        "semana", "mes", "trimestre", "é_fim_de_semana", "periodo_dia"
    ]

    rename_map = {c.lower(): c for c in EXPECTED_COLUMNS}
    df = df.rename(columns=lambda c: rename_map.get(c.lower(), c))

    for col in EXPECTED_COLUMNS:
        if col not in df.columns:
            df[col] = 0.0

    model_path = get_or_download_model(request.path_model)

    # Rodar o modelo
    try:
        if model_path.endswith(".json"):  
            model = xgb.Booster()
            model.load_model(model_path)

            X = df.select_dtypes(include=[np.number])
            if X.empty:
                raise HTTPException(400, "Nenhuma coluna numérica encontrada nos dados")

            dmatrix = xgb.DMatrix(X)
            preds = model.predict(dmatrix)

        elif model_path.endswith(".h5"):  
            model = load_model(model_path, compile=False)

            X = df.select_dtypes(include=[np.number]).values
            if X.size == 0:
                raise HTTPException(400, "Nenhuma coluna numérica encontrada nos dados")

            X = X.reshape(1, X.shape[0], X.shape[1])
            preds = model.predict(X).flatten()

        else:
            raise HTTPException(400, "Formato de modelo não suportado (esperado .json ou .h5)")

    except Exception as e:
        raise HTTPException(500, f"Erro ao rodar modelo: {e}")

    results = []
    for ts, pred in zip(df["timestamp"], preds.tolist()):
        results.append({
            "timestamp": ts,
            "RUL_pred_adj": max(pred, 0),         
            "RUL_pred_adj_h": max(pred, 0) / 2
        })

    return {
        "machine_id": request.machine_id,
        "predictions": results
    }
