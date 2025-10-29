#!/usr/bin/env python3
"""
Programa MQTT que escuta tópicos e salva mensagens em arquivos JSON usando TinyDB.
Cria novos arquivos a cada 60 minutos de log.
Lê configurações do arquivo .env e tópicos do arquivo topicos_dispositivos.txt
"""

import os
import json
import time
import logging
from datetime import datetime, timedelta
from typing import Dict, Any, List
import threading
from pathlib import Path
import subprocess

import paho.mqtt.client as mqtt
from dotenv import load_dotenv
from pymongo import MongoClient

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class MQTTLogger:
    def __init__(self):
        # Carregar variáveis do arquivo .env
        load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")
        
        # Cria conexão ao MongoDB
        self.mongo_uri = "mongodb://172.18.0.2:27017/"
        self.mongo_db = "broker_data"
        self.mongo_collection = "messages"

        # Configurações das variáveis de ambiente
        self.mqtt_broker = os.getenv('HOST_IP', 'localhost')
        self.mqtt_port = int(os.getenv('HOST_PORT', '1883'))
        self.mqtt_username = os.getenv('MQTT_USERNAME')
        self.mqtt_password = os.getenv('MQTT_PASSWORD')
        self.log_directory = os.getenv('LOG_DIRECTORY', './logs')
        self.log_interval_minutes = int(os.getenv('LOG_INTERVAL_MINUTES', '60'))
        
        # Ler tópicos do arquivo topicos_dispositivos.txt
        self.mqtt_topics = self._load_topics_from_file()
        
        # Configurações internas
        self.client = None
        self.is_running = False
        
        # Criar diretório de logs se não existir
        Path(self.log_directory).mkdir(parents=True, exist_ok=True)
        
        # Inicializar cliente MQTT
        self._setup_mqtt_client()

        # Configuração do Worker
        self.pipeline_worker_thread = None
    
    def _run_pipeline_worker(self):
        pipeline_script_path = Path(__file__).resolve().parent.parent / "data_pipeline.py"
        
        while self.is_running:
            try:
                logger.info("WORKER: Iniciando execução do data_pipeline.py...")
                
                # Executa o script data_pipeline.py
                result = subprocess.run(
                    ["python3", str(pipeline_script_path)],
                    capture_output=True,
                    text=True,
                    check=False
                )

                # Log da saída do script
                if result.stdout:
                    logger.info(f"WORKER: Saída do pipeline:\n{result.stdout}")
                if result.stderr:
                    logger.error(f"WORKER: Erro no pipeline:\n{result.stderr}")

                if result.returncode == 0:
                    logger.info("WORKER: data_pipeline.py executado com sucesso.")
                else:
                    logger.error(f"WORKER: data_pipeline.py finalizou com erro (código: {result.returncode}).")

            except Exception as e:
                logger.error(f"WORKER: Falha ao executar o subprocesso do pipeline: {e}")

            # Espera por uma hora antes da próxima execução
            logger.info("WORKER: Aguardando 1 hora para a próxima execução do pipeline.")
            for _ in range(3600): # Espera em incrementos de 1 segundo
                if not self.is_running:
                    break
                time.sleep(1)
        
    def _load_topics_from_file(self) -> List[str]:
        """Carrega tópicos do arquivo topicos_disponiveis.txt"""
        topics_file = "topicos_disponiveis.txt"
        topics = []
        
        try:
            if os.path.exists(topics_file):
                with open(topics_file, 'r', encoding='utf-8') as f:
                    for line_num, line in enumerate(f, 1):
                        line = line.strip()
                        
                        # Ignorar linhas vazias e comentários
                        if line and not line.startswith('#'):
                            topics.append(line)
                            logger.info(f"Tópico carregado: {line}")
                
                logger.info(f"Carregados {len(topics)} tópicos do arquivo {topics_file}")
            else:
                logger.warning(f"Arquivo {topics_file} não encontrado. Usando tópico padrão '#'")
                topics = ['#']
                
        except Exception as e:
            logger.error(f"Erro ao ler arquivo de tópicos: {e}")
            logger.info("Usando tópico padrão '#'")
            topics = ['#']
            
        return topics
        
    def _setup_mqtt_client(self):
        """Configura o cliente MQTT"""
        self.client = mqtt.Client()
        
        # Configurar callbacks
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.on_disconnect = self._on_disconnect
        
        # Configurar autenticação se fornecida
        if self.mqtt_username and self.mqtt_password:
            self.client.username_pw_set(self.mqtt_username, self.mqtt_password)
            
        # Configurar TLS se necessário
        if os.getenv('MQTT_TLS', 'false').lower() == 'true':
            self.client.tls_set()
            
    def _on_connect(self, client, userdata, flags, rc):
        """Callback chamado quando conecta ao broker MQTT"""
        if rc == 0:
            logger.info(f"Conectado ao broker MQTT {self.mqtt_broker}:{self.mqtt_port}")
            
            # Inscrever nos tópicos
            for topic in self.mqtt_topics:
                topic = topic.strip()
                if topic:
                    client.subscribe(topic)
                    #logger.info(f"Inscrito no tópico: {topic}")
        else:
            logger.error(f"Falha na conexão MQTT com código: {rc}")
            
    def _on_message(self, client, userdata, msg):
        """Callback chamado quando uma mensagem é recebida"""
        mongo_client = None
        try:
            mongo_client = MongoClient(self.mongo_uri, serverSelectionTimeoutMS=5000)
            db = mongo_client[self.mongo_db]
            collection = db[self.mongo_collection]
            
            # Preparar dados da mensagem
            message_data = {
                'timestamp': datetime.now().isoformat(),
                'topic': msg.topic,
                'payload': msg.payload.decode('utf-8') if msg.payload else '',
                'qos': msg.qos,
                'processed': False
            }    
            
            # Insert into MongoDB
            collection.insert_one(message_data)
            
        except Exception as e:
            logger.error(f"Erro ao processar mensagem: {e}")
        finally:
            # Fecha a conexão se ela foi criada com sucesso
            if mongo_client:
                mongo_client.close()
            
    def _on_disconnect(self, client, userdata, rc):
        """Callback chamado quando desconecta do broker MQTT"""
        if rc != 0:
            logger.warning(f"Desconexão inesperada do broker MQTT. Código: {rc}")
        else:
            logger.info("Desconectado do broker MQTT")
        
    def connect(self):
        """Conecta ao broker MQTT"""
        try:
            logger.info(f"Conectando ao broker MQTT {self.mqtt_broker}:{self.mqtt_port}")
            self.client.connect(self.mqtt_broker, self.mqtt_port, 60)
            
            # Iniciar loop em thread separada
            self.is_running = True
            self.client.loop_start()
            
            # Iniciar a thread do worker do pipeline
            self.pipeline_worker_thread = threading.Thread(target=self._run_pipeline_worker, daemon=True)
            self.pipeline_worker_thread.start()
            logger.info("Worker do pipeline iniciado em segundo plano.")
            
            logger.info("Cliente MQTT iniciado com sucesso")
            
        except Exception as e:
            logger.error(f"Erro ao conectar ao broker MQTT: {e}")
            raise
            
    def disconnect(self):
        """Desconecta do broker MQTT"""
        try:
            if self.is_running:
                self.is_running = False
                logger.info("Sinalizando para as threads pararem...")

            if self.client:
                self.client.loop_stop()
                self.client.disconnect()

            # Espera a thread do worker terminar
            if self.pipeline_worker_thread and self.pipeline_worker_thread.is_alive():
                logger.info("Aguardando o worker do pipeline finalizar...")
                self.pipeline_worker_thread.join(timeout=5) # Espera até 5 segundos

            logger.info("Cliente MQTT e worker desconectados")
            
        except Exception as e:
            logger.error(f"Erro ao desconectar: {e}")
            
    def run(self):
        """Executa o logger MQTT"""
        try:
            self.connect()
            
            # Manter o programa rodando
            while self.is_running:
                time.sleep(1)
                
        except KeyboardInterrupt:
            logger.info("Interrupção recebida, encerrando...")
        except Exception as e:
            logger.error(f"Erro durante execução: {e}")
        finally:
            self.disconnect()

def main():
    """Função principal"""
    logger.info("Iniciando MQTT Logger...")
    
    # Mostrar configurações
    logger.info("Configurações:")
    logger.info(f"  Broker: {os.getenv('MQTT_BROKER', 'localhost')}")
    logger.info(f"  Porta: {os.getenv('MQTT_PORT', '1883')}")
    logger.info(f"  Diretório de logs: {os.getenv('LOG_DIRECTORY', './logs')}")
    logger.info(f"  Intervalo de rotação: {os.getenv('LOG_INTERVAL_MINUTES', '60')} minutos")
    
    # Criar e executar o logger
    logger_mqtt = MQTTLogger()
    
    # Mostrar tópicos carregados
    logger.info(f"Tópicos configurados ({len(logger_mqtt.mqtt_topics)}):")
    for i, topic in enumerate(logger_mqtt.mqtt_topics, 1):
        logger.info(f"  {i:2d}. {topic}")
    
    logger_mqtt.run()

if __name__ == "__main__":
    main()
