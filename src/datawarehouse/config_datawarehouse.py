import psycopg2
import os
import time


DB_USER = os.getenv("DB_USER_DW")
DB_PASS = os.getenv("DB_PASS_DW")
DB_HOST = os.getenv("DB_HOST_DW")
DB_PORT = os.getenv("DB_PORT_DW")
DB_NAME = os.getenv("DB_NAME_DW")


def wait_for_db():
    while True:
        try:
            conn = psycopg2.connect(
                dbname=DB_NAME,
                user=DB_USER,
                password=DB_PASS,
                host=DB_HOST,
                port=DB_PORT
            )
            conn.close()
            print("Banco pronto!")
            break
        except psycopg2.OperationalError:
            time.sleep(2)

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


def config_db():

    conn = None
    try:
        conn = get_db_connection()

        cur = conn.cursor()
        cur.execute("CREATE EXTENSION IF NOT EXISTS timescaledb;")
        conn.commit()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS itu693 (
                timestamp        TIMESTAMPTZ      NOT NULL,
                Auto             DOUBLE PRECISION NULL,
                Bat_V            DOUBLE PRECISION NULL,
                Char_V           DOUBLE PRECISION NULL,
                Cool_T           DOUBLE PRECISION NULL,
                EngRT_H          DOUBLE PRECISION NULL,
                Eng_RPM          DOUBLE PRECISION NULL,
                Fuel_Con         DOUBLE PRECISION NULL,
                Fuel_L           DOUBLE PRECISION NULL,
                Man              DOUBLE PRECISION NULL,
                Oil_L            DOUBLE PRECISION NULL,
                Oil_P            DOUBLE PRECISION NULL,
                Recalque         DOUBLE PRECISION NULL,
                Starts_N         DOUBLE PRECISION NULL,
                Stop             DOUBLE PRECISION NULL,
                Succao           DOUBLE PRECISION NULL,
                hora             DOUBLE PRECISION NULL,
                minuto           DOUBLE PRECISION NULL,
                segundo          DOUBLE PRECISION NULL,
                dia              DOUBLE PRECISION NULL,
                dia_da_semana    DOUBLE PRECISION NULL,
                dia_do_ano       DOUBLE PRECISION NULL,
                semana           DOUBLE PRECISION NULL,
                mes              DOUBLE PRECISION NULL,
                trimestre        DOUBLE PRECISION NULL,
                é_fim_de_semana  DOUBLE PRECISION NULL,
                periodo_dia      DOUBLE PRECISION NULL,
                PRIMARY KEY (timestamp)
            );
        """)
        conn.commit()

        #Transforma a tabela em uma HYPERTABLE, que é melhor para series temporais
        try:
            cur.execute("SELECT create_hypertable('itu693', 'timestamp', if_not_exists => TRUE);")
            conn.commit()
            print("Hypertable criada com sucesso!")
        except psycopg2.errors.lookup("01000"):
            print("Hypertable 'itu693' já existe.")
            conn.rollback()


    except Exception as e:
        print(f"Ocorreu um erro: {e}")

    finally:
        if conn is not None:
            cur.close()
            conn.close()
            print("Conexão fechada.")


if __name__ == "__main__":
    wait_for_db()
    config_db()