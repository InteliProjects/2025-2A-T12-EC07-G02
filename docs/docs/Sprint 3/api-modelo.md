---
title: API Modelo
sidebar_position: 4
---

# Documentação da API de Comunicação com o Modelo

## Descrição
Esta API, desenvolvida com FastAPI, recebe os dados de previsões baseadas em um modelo LSTM treinado para prever valores futuros de RPM (rotações por minuto) de uma bomba específica. A API recebe uma sequência de dados de entrada, processa-os e retorna as previsões para os próximos dias.

## Funcionalidades
- **Endpoint `/predict`**: Recebe uma lista de pontos de dados contendo timestamp, recurso e valor. Retorna as previsões de RPM para os próximos dias.

## Requisitos
- **Quantidade mínima de dados**: É necessário enviar pelo menos 1440 pontos de dados.
- **Modelo e objetos pré-carregados**:
  - Modelo LSTM: `./model/lstm_previsao_4dias.h5`
  - Scaler: `./model/scaler_previsao.pkl`
  - Label Encoder: `./model/label_encoder_resource.pkl`

## Fluxo de Operação
1. **Validação dos Dados**:
   - Verifica se a quantidade de pontos enviados é suficiente.
   - Valida se o recurso enviado é reconhecido pelo modelo.

2. **Pré-processamento**:
   - Codifica o recurso utilizando o Label Encoder.
   - Normaliza os dados com o Scaler.

3. **Previsão**:
   - Gera previsões utilizando o modelo LSTM.
   - Desnormaliza os valores previstos para o formato original.

4. **Resposta**:
   - Retorna uma lista de previsões contendo o dia futuro e o valor previsto de RPM.

## Exemplo de Requisição
### Endpoint
`POST /predict`

### Corpo da Requisição
```json
{
  "data": [
    {
      "timestamp": "2025-09-15T00:00:00Z",
      "resource": "engine_1",
      "value": 1500.0
    },
    {
      "timestamp": "2025-09-15T00:01:00Z",
      "resource": "engine_1",
      "value": 1502.0
    }
    // ... mais pontos de dados ...
  ]
}
```

### Resposta da chamada

```json
{
  "predictions": [
    {
      "dia_futuro": 1,
      "valor_previsto_rpm": 1498.5
    },
    {
      "dia_futuro": 2,
      "valor_previsto_rpm": 1501.2
    }
    // ... mais previsões ...
  ]
}
```

### Tratamento de Erros

- 400 Bad Request:

    - Quantidade insuficiente de dados.
    - Recurso não reconhecido pelo modelo.

- 500 Internal Server Error

    - Erro ao normalizar os dados.
    - Erro ao realizar a previsão.