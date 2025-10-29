---
title: Documentação da Pipeline de Dados
sidebar_position: 3
---

# Documentação da Pipeline de Dados

O arquivo `data_pipeline.py` é responsável por extrair dados de uma coleção MongoDB, transformá-los em dados estruturados para uso de nosso Back-end, passar por um script de pré-processamento externo e, finalmente, carregar os dados pré-processados em uma tabela no Data Warehouse (DWH).

## 1. Configuração e Inicialização

O script inicializa configurações de ambiente, caminhos e conexões com os bancos de dados.

### Dependências
O script requer os módulos: `os`, `json`, `sys`, `pandas`, `pymongo`, `dotenv`, `pathlib` (`Path`), e `subprocess`.

### Variáveis de Conexão e Configuração
| Variável | Valor Padrão/Origem | Descrição |
| :--- | :--- | :--- |
| **`MONGO_URI`** | `"mongodb://172.18.0.2:27017/"` | URI de conexão para o servidor MongoDB. *Nota: Um ajuste é marcado para usar o DNS do Docker ou variáveis de ambiente.* |
| **`MONGO_DB`** | `"broker_data"` | Nome do banco de dados MongoDB. |
| **`MONGO_COLLECTION`** | `"messages"` | Nome da coleção MongoDB que armazena as mensagens. |
| **`DB_TABLE`** | `"itu693"` | Nome da tabela no Data Warehouse onde os dados serão inseridos. |

O script também carrega variáveis de ambiente do arquivo **`.env`** localizado no diretório pai (`parent`) e utiliza funções de configuração de banco de dados (`get_db_connection`, `config_db`) de um módulo externo (`datawarehouse.config_datawarehouse`).

## 2. Funções da Pipeline

### 2.1. Puxar dados do banco não-relacional `fetch_data_from_mongo(batch_size=1000)`

Esta função lida com a **Extração (Extraction)** e a **Transformação (Transformation)** inicial dos dados.

| Parâmetro | Tipo | Descrição |
| :--- | :--- | :--- |
| `batch_size` | `int` | O número máximo de documentos a serem buscados e processados em uma execução. Padrão: 1000. |

#### Fluxo de Operação:
1. **Busca:** Consulta a coleção `MONGO_COLLECTION` por documentos que **não** tenham o campo `"processed"` definido como `True`. Limita a busca pelo `batch_size`.
2. **Transformação:**
    * Itera sobre os documentos retornados.
    * Extrai o **`resource`** do campo `"topic"` (o último segmento após `/`).
    * Extrai o **`timestamp`**.
    * Faz o *parsing* do campo `"payload"` (que é uma string JSON aninhada).
    * Extrai o **`value`** navegando na estrutura aninhada do `payload` (assumindo uma estrutura de dicionários aninhados com uma única chave em cada nível: `payload_data -> inner_dict -> inner_most_dict -> value`).
    * Monta um dicionário com `{"timestamp": ..., "resource": ..., "value": ...}` para o processamento.
3. **Marcação de Processamento:** Após a coleta bem-sucedida, atualiza os documentos extraídos no MongoDB, definindo o campo `"processed"` como `True`, garantindo que não sejam processados novamente.
4. **Retorno:** Retorna uma lista de dicionários com os dados transformados (`data_to_process`).

### 2.2. Função de pré-processamento `preprocess_data(data, output_file)`

Esta função orquestra a etapa de **Pré-processamento** chamando um script externo.

| Parâmetro | Tipo | Descrição |
| :--- | :--- | :--- |
| `data` | `list` | Lista de dicionários retornada por `fetch_data_from_mongo`. |
| `output_file` | `Path` | Caminho completo onde o script de pré-processamento deve salvar o arquivo de saída (espera-se ser um CSV). |

#### Fluxo de Operação:
1. **Setup de Diretórios:** Cria um diretório temporário (`./temp`) e um diretório para *scalers* (`./data_scalers/scalers`).
2. **Entrada Temporária:** Salva os dados de entrada (`data`) em um arquivo JSON temporário (`./temp/temp_input.json`).
3. **Execução Externa:** Executa o script de pré-processamento **`preprocessing.py`** usando `subprocess`.
    * **Caminho do Script:** O script é esperado em um caminho relativo: `../datascience/preprocessing/preprocessing.py`.
    * **Argumentos:** O script externo é chamado com o caminho do arquivo JSON de entrada e o caminho do arquivo de saída como argumentos: `python3 <script_path> <input_file> <output_file>`.
4. **Limpeza:** Remove o arquivo JSON temporário (`temp_input.json`) após a execução.
5. **Retorno:** Retorna `True` se a execução for bem-sucedida (código de retorno 0) e `False` em caso de erro.

### 2.3. Função para salvar infos no DWH `insert_into_dwh(csv_path)`

Esta função lida com a fase de **Carga (Load)** dos dados.

| Parâmetro | Tipo | Descrição |
| :--- | :--- | :--- |
| `csv_path` | `Path` | Caminho para o arquivo CSV contendo os dados pré-processados. |

#### Fluxo de Operação:
1. **Conexão:** Estabelece uma conexão com o Data Warehouse usando `get_db_connection()`.
2. **Leitura:** Lê o arquivo CSV em um `pandas.DataFrame`.
3. **Formato de Colunas:** Converte todos os nomes de colunas do DataFrame para minúsculas.
4. **Preparação da Query:** Constrói uma query `INSERT INTO` genérica para a tabela `DB_TABLE`, utilizando *placeholders* (`%s`).
5. **Inserção:** Itera sobre as linhas do DataFrame:
    * Trata valores `NaN` do pandas como `None` (para serem convertidos em `NULL` no banco de dados).
    * Executa a query `INSERT` para cada linha.
6. **Commit:** Executa `conn.commit()` para salvar as alterações no DWH.
7. **Tratamento de Erros:** Em caso de exceção, executa `conn.rollback()` e imprime a mensagem de erro.
8. **Fechamento:** Garante o fechamento do cursor e da conexão do banco de dados no bloco `finally`.

## 3. Função `main`

A função `main` coordena a execução de toda a pipeline.

1. Chama `config_db()` para configurar o Data Warehouse (se necessário).
2. Executa `fetch_data_from_mongo()`. Se nenhum dado for retornado, a pipeline é encerrada.
3. Define o caminho de saída para o CSV (`./temp/processed_data.csv`).
4. Executa `preprocess_data()`. Se falhar, a pipeline é interrompida.
5. Executa `insert_into_dwh()` com o caminho do CSV pré-processado.
6. Imprime uma mensagem de sucesso ao final.

## 4. Conclusão

&emsp;A pipeline de dados descrita neste documento implementa, de maneira concisa, o tratamento de dados necessário para alimentar o modelo de predição do projeto *DataPumps*. A estrutura modular desse microsserviço permite fácil manutenção e escalabilidade, possibilitando melhorias ou adaptações, caso as regras de negócio de funcionamento do projeto sejam alteradas.

&emsp; Este microsserviço é, portanto, **essencial** para o ótimo funcionamento de todo projeto, uma vez que, com a má "alimentação" do modelo por dados desestruturados e mal tratados, a qualidade do modelo é extremamente afetada.