import psycopg2
import os
import pandas as pd
from psycopg2.extras import execute_values
from dotenv import load_dotenv

load_dotenv()

DB_USER = os.getenv("DB_USER_DW")
DB_PASS = os.getenv("DB_PASS_DW")
DB_HOST = os.getenv("DB_HOST_LOCAL")  
DB_PORT = os.getenv("DB_PORT_LOCAL")   
DB_NAME = os.getenv("DB_NAME_DW")  

TABLE_NAME = "itu693"
CSV_PATH = "./df_train_693.csv"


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
        print(f"Erro de conexão: {e}")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


def popular_com_csv():
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        print("Carregando CSV...")
        df = pd.read_csv(CSV_PATH)

        df["timestamp"] = pd.to_datetime(df["timestamp"])

        columns = [
            "timestamp", "Auto", "Bat_V", "Char_V", "Cool_T", "EngRT_H", "Eng_RPM",
            "Fuel_Con", "Fuel_L", "Man", "Oil_L", "Oil_P", "Recalque", "Starts_N",
            "Stop", "Succao", "hora", "minuto", "segundo", "dia", "dia_da_semana",
            "dia_do_ano", "semana", "mes", "trimestre", "é_fim_de_semana", "periodo_dia"
        ]

        records = df[columns].values.tolist()

        insert_query = f"""
            INSERT INTO {TABLE_NAME} ({", ".join(columns)})
            VALUES %s
            ON CONFLICT (timestamp) DO NOTHING;
        """

        print(f"Inserindo {len(records)} registros na tabela {TABLE_NAME}...")
        execute_values(cur, insert_query, records)

        conn.commit()
        print("Inserção concluída com sucesso.")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

    finally:
        if conn is not None:
            cur.close()
            conn.close()
            print("Conexão fechada.")


if __name__ == "__main__":
    popular_com_csv()
