---
title: Rotas
sidebar_position: 3
---

# Rotas desenvolvidas  

Nesta sprint, desenvolvemos as rotas CRUD básicas para consulta ao banco de dados em todas as tabelas planejadas.  
Para garantir uma documentação mais clara e testes mais organizados, utilizamos o **Swagger**, um ecossistema de ferramentas open-source para projetar, construir, documentar e consumir APIs.  

---

# Como acessar e testar as rotas  

### 1. Acessar o diretório principal
Na pasta do repositório clonado, execute:  

```bash
cd src
```

### 2. Iniciar os containers do sistema

```bash
docker compose up -d --build
```

### 3. Configurar o Data Warehouse

* Acesse a pasta do Data Warehouse:

```bash
cd datawarehouse
```

* Crie um ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate
```

* Instale as dependencias necessárias

```bash
pip install -r requirements.txt
```

### 4. Popular o banco de dados

Ainda dentro do diretório datawarehouse, execute:

```bash
python3 popular_com_dados_fakes.py
```

### 5. Acessar a documentação das rotas

Abra o navegador e acesse:

```bash
http://localhost:8000/docs
```
