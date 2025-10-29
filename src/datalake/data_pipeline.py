import os
import json
import sys
import pandas as pd
from pymongo import MongoClient
from dotenv import load_dotenv
from pathlib import Path
import subprocess

sys.path.append(str(Path(__file__).resolve().parent.parent))
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

from datawarehouse.config_datawarehouse import get_db_connection, config_db

# Configurações do MongoDB
MONGO_URI = "mongodb://172.18.0.2:27017/" # Ajustar depois: o DNS do docker não reconhece o URI no .env
MONGO_DB = "broker_data"
MONGO_COLLECTION = "messages"

DB_TABLE = "itu693"

# Conexão com o MongoDB
mongo_client = MongoClient(MONGO_URI)
mongo_db = mongo_client[MONGO_DB]
mongo_collection = mongo_db[MONGO_COLLECTION]

def fetch_data_from_mongo(batch_size=1000):
    try:
        cursor = mongo_collection.find({"processed": {"$ne": True}}).limit(batch_size)
        
        data_to_process = []
        doc_ids_to_update = []

        for doc in cursor:
            try:
                topic_parts = doc.get("topic", "").split('/')
                if len(topic_parts) < 5:
                    continue

                resource = topic_parts[-1]
                timestamp = doc.get("timestamp")
                
                payload_str = doc.get("payload")
                if not payload_str or not timestamp:
                    continue

                payload_data = json.loads(payload_str)
                
                # Extrai o valor de dentro da estrutura aninhada do payload
                inner_dict = next(iter(payload_data.values()))
                inner_most_dict = next(iter(inner_dict.values()))
                value = next(iter(inner_most_dict.values()))

                data_to_process.append({
                    "timestamp": timestamp,
                    "resource": resource,
                    "value": value
                })
                doc_ids_to_update.append(doc["_id"])

            except (json.JSONDecodeError, StopIteration, IndexError, TypeError):
                # Pula documentos com formato inesperado
                continue

        if doc_ids_to_update:
            mongo_collection.update_many(
                {"_id": {"$in": doc_ids_to_update}}, 
                {"$set": {"processed": True}}
            )

        return data_to_process
    
    except Exception as e:
        print(f"Erro ao buscar e transformar dados do MongoDB: {e}")
        return []


def preprocess_data(data, output_file):
    try:
        # Definir caminhos para arquivos temporários
        temp_dir = Path("./temp")
        temp_dir.mkdir(exist_ok=True)
        
        input_file = temp_dir / "temp_input.json"
        scaler_dir = Path("./data_scalers/scalers")
        scaler_dir.mkdir(parents=True, exist_ok=True)

        # Salvar os dados transformados em um arquivo JSON temporário
        with open(input_file, "w") as f:
            json.dump(data, f)

        base_dir = Path(__file__).resolve().parent
        preprocessing_script_path = base_dir.parent / "datascience" / "preprocessing" / "preprocessing.py"
        
        result = subprocess.run(
            [
                "python3", # Usar python3 para consistência
                str(preprocessing_script_path), # Usar o caminho absoluto
                str(input_file), 
                str(output_file),
            ],
            check=True,
            capture_output=True,
            text=True
        )

        input_file.unlink(missing_ok=True)
        
        print(f"Pré-processamento concluído. Dados salvos em {output_file}")
        return True

    except subprocess.CalledProcessError as e:
        print(f"Erro ao executar o script de pré-processamento: {e}")
        print("Output:", e.stdout)
        print("Error:", e.stderr)
        return False
    except Exception as e:
        print(f"Erro no processo de pré-processamento: {e}")
        return False

def insert_into_dwh(csv_path):
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            print("Não foi possível conectar ao Data Warehouse.")
            return

        cur = conn.cursor()
        
        df = pd.read_csv(csv_path)

        df.columns = [c.lower() for c in df.columns]

        cols = ','.join([f'"{c}"' for c in df.columns]) 
        placeholders = ','.join(['%s'] * len(df.columns))
        query = f"INSERT INTO {DB_TABLE} ({cols}) VALUES ({placeholders})"

        # Iterar sobre as linhas do DataFrame e inserir no banco
        for index, row in df.iterrows():
            values = [None if pd.isna(v) else v for v in row]
            cur.execute(query, values)

        conn.commit()
        print(f"{len(df)} linhas inseridas com sucesso no Data Warehouse.")

    except Exception as e:
        print(f"Erro ao inserir dados no Data Warehouse: {e}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            cur.close()
            conn.close()

def main():
    config_db()
    
    print("Iniciando pipeline de dados...")
    
    # Buscar e transformar dados do MongoDB
    data = fetch_data_from_mongo()
    if not data:
        print("Nenhum dado novo para processar encontrado no MongoDB.")
        return

    # Pré-processar os dados e gerar o CSV
    output_file_path = Path("./temp/processed_data.csv")
    success = preprocess_data(data, output_file_path)
    if not success:
        print("Pipeline interrompido devido a erro no pré-processamento.")
        return

    insert_into_dwh(output_file_path)
    
    print("Pipeline de dados executado com sucesso.")

if __name__ == "__main__":
    main()