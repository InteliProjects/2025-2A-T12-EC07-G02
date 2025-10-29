---
title: Instruções do Projeto
sidebar_position: 9
---

# Execução do Projeto

&emsp; Este documento descreve como configurar e executar o projeto de Manutenção Preditiva desenvolvido pro **Itu Bombas**.



## Instalar o Docker 

**No windows e mac**

&emsp; Para windows e mac, entre em https://www.docker.com/products/docker-desktop e baixe o docker correto para o seu computador. Após instalado, reinicie a sua máquina. 

**No linux**

```
# Baixar o script oficial do Docker
curl -fsSL https://get.docker.com -o get-docker.sh

# Executar o script
sudo sh get-docker.sh

# Verificar a instalação
docker --version

# Adicionar usuário atual ao grupo docker (para não precisar usar sudo)
sudo usermod -aG docker $USER

# (Opcional) Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" \
  -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
docker-compose --version

```

&emsp; Verifique se ele foi instalado corretamente 

```
docker --version
```

&emsp; No linux, instale também o docker compose 

```
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
docker-compose --version
```

## env

&emsp; Na raiz do projeto, crie um arquivo chamado .env com o seguinte conteúdo:

```
# MQTT
HOST_IP=54.211.8.142
HOST_PORT=1883
MQTT_USERNAME=mosquitto
MQTT_PASSWORD=itubombas
DISCOVERY_TIMEOUT=900
MQTT_TLS=false

# MONGODB
MONGO_URI=mongodb://mongodb:27017/
MONGO_DB=broker_data
MONGO_COLLECTION=messages

# DATABASE
SECRET_KEY=secrets.token_urlsafe(32)
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=120

DATABASE_URL=postgresql://user:password@db:5432/db_datapumps

# Para containers (rede docker)
DB_USER_DW=usuario_dw
DB_PASS_DW=senha_forte_dw
DB_HOST_DW=timescaledb
DB_PORT_DW=5432
DB_NAME_DW=datapumps

# Para acesso local (se precisar rodar scripts pelo host)
DB_HOST_LOCAL=localhost
DB_PORT_LOCAL=1337

# Bucket Supabase
SUPABASE_URL = https://nztzzhqdorlpvkgjmcbe.supabase.co
SUPABASE_KEY = eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im56dHp6aHFkb3JscHZrZ2ptY2JlIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1ODY4MTY2MCwiZXhwIjoyMDc0MjU3NjYwfQ.5FJANQ5syEGc6zGtkgC3Wv1FNrDFKYyZygAfGli-30g
```

## Rodar o projeto

&emsp; Na raiz do projeto, rode:

```
docker-compose up --build
```

&emsp; Isso irá:

* **backend_app:** Backend da aplicação (porta 8000)

* **frontend_app:** Frontend em React (porta 3000)

* **db_datapumps:** Banco de dados PostgreSQL (porta 5432)

* **mongodb:** Banco de dados MongoDB (porta 27017)

* **consumer:** Serviço de consumo de dados conectado ao MongoDB

* **timescaledb_dw:** Banco de dados TimescaleDB para Data Warehouse (porta 1337)

* **api-modelo:** API do modelo preditivo (porta 8005)

* **init_dw:** Serviço de inicialização/configuração do Data Warehouse

## Acessar o projeto


* **Frontend:** http://localhost:3000

* **Documentação das rotas da API (Swagger do backend):** http://localhost:8000/docs

* **API root (backend):** http://localhost:8000

* **API do modelo:** http://localhost:8005

## Finalizar

&emsp; Ao finalizar, rode o comando

```
docker-compose down
```