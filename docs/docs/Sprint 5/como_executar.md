---
title: Guia de Execução da Solução
sidebar_position: 4
---

import useBaseUrl from '@docusaurus/useBaseUrl';

# Guia de Execução da Solução

&emsp; Este documento descreve o passo a passo necessário para executar a solução localmente, desde o processo de clonagem do repositório até o acesso ao Front-end e à documentação da API. O objetivo é garantir que qualquer membro da equipe consiga reproduzir o ambiente de execução de forma simples, padronizada e independente.

---

## 1. Clonando o Repositório

  O primeiro passo é clonar o repositório da solução em sua máquina local. Execute o seguinte comando no terminal:

```bash
git clone https://github.com/Inteli-College/2025-2A-T12-EC07-G02.git
```

&emsp; Após a clonagem, acesse o diretório principal da aplicação:

```bash
cd 2025-2A-T12-EC07-G02
```

---

## 2. Subindo os Containers com Docker

&emsp; A solução utiliza Docker para orquestrar os serviços de forma isolada e reprodutível. Para iniciar todos os containers necessários, basta executar o comando abaixo:

```bash
cd src/
docker compose up -d
```

&emsp; O parâmetro `-d` faz com que os containers rodem em modo desacoplado (detached mode), permitindo que você continue utilizando o terminal. Durante esta etapa, toda a infraestrutura principal (Back-end, Banco de Dados e Front-end) será inicializada automaticamente.

&emsp; Observação: Nesta versão, a parte de dados está sendo mockada. Tivemos dificuldades na integração direta com o Data Lake e o Data Warehouse, portanto os dados estão sendo gerados localmente de forma controlada.

---

## 3. Configurando o Data Warehouse

&emsp; O módulo de Data Warehouse é responsável por gerar e popular os dados simulados que serão utilizados pela aplicação. Para isso, siga as instruções abaixo:

1. Acesse o diretório do Data Warehouse:

   ```bash
   cd datawarehouse
   ```

2. Certifique-se de que possui o Python 3 instalado:

   ```bash
   python --version
   ```

3. Crie um ambiente virtual para isolar as dependências do projeto:

   ```bash
   python -m venv venv
   ```

4. Ative o ambiente virtual:

   * **Linux/macOS**

     ```bash
     source ./venv/bin/activate
     ```
   * **Windows (PowerShell)**

     ```bash
     .\venv\Scripts\activate
     ```

5. Instale as dependências necessárias:

   ```bash
   pip install -r requirements.txt
   ```

6. Execute o script responsável por popular o banco com dados falsos:

   ```bash
   python popular_com_dados_fakes.py
   ```

&emsp; Após a execução, o banco estará preenchido com dados simulados, permitindo que o restante da aplicação funcione normalmente.

---

## 4. Acessando a Aplicação

  Com os containers em execução e o banco de dados populado, você já pode acessar a aplicação:

* Front-end:
  [http://localhost:3000](http://localhost:3000)

&emsp; Interface web principal, onde é possível visualizar os dados e interagir com o sistema. Para acessar pela primeira vez basta usar as credênciais:

```
Email: admin@teste.com
Senha: 123123
```

&emsp; Por meio dela crie um novo usuário e testes as funcionalidades dos diferentes níveis de acesso.

* Documentação da API (Swagger):
  [http://localhost:8000/docs](http://localhost:8000/docs)

&emsp; Página gerada automaticamente pelo FastAPI, exibindo todas as rotas disponíveis, seus parâmetros e exemplos de uso.

---

## 5. Parando a Aplicação

  Para encerrar a execução de todos os containers, utilize o comando:

```bash
docker compose down -v
```

&emsp; Isso encerrará todos os serviços, liberando os recursos utilizados durante a execução.

---

## 6. Considerações Finais

&emsp; O ambiente de execução foi estruturado de modo a garantir portabilidade, isolamento e reprodutibilidade.

&emsp; A decisão de mockar os dados foi essencial para manter o fluxo de desenvolvimento e testes enquanto as integrações com o Data Lake e o Data Warehouse são finalizadas. Dessa forma, é possível validar todo o pipeline da aplicação do Back-end ao Front-end com dados simulados, sem comprometer a lógica ou o funcionamento geral da solução.

&emsp; Assim que as integrações reais forem restabelecidas, o processo de execução permanecerá o mesmo, exigindo apenas ajustes nos arquivos de configuração de ambiente e conexões de dados.

---