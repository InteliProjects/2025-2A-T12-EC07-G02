---
title: Modelo de Previsão de RUL
sidebar_position: 3
---

# Modelo de Previsão de RUL

## Visão Geral

Nesta sprint, reestruturamos o **pré-processamento** dos dados de sensores para torná-los mais eficientes, coerentes e melhor aproveitáveis por modelos de séries temporais. Em seguida, treinamos um modelo de **regressão XGBoost** para prever o **RUL** (*Remaining Useful Life*) numa malha de 30 minutos.

A seguir apresentamos:

- A pipeline revisada de pré-processamento  
- O motivo da escolha do XGBoost  
- O processo de treinamento e validação  
- Como reproduzir os resultados  
- Por que a granularização temporal é importante  


## Pipeline de Pré-processamento (reestruturada)

A nova pipeline foi desenhada para entregar dados mais prontos para modelos de previsão. As etapas principais:

1. **Limpeza de dados refinada**  
   - Conversão do `timestamp` para UTC e coerção de tipos  
   - Remoção de duplicatas, valores nulos e leituras fora dos limites plausíveis  
   - Tratamento de outliers por IQR ou método z-score, com salvaguardas para variância zero  

2. **Geração de `warning` paramétrica**  
   - Regras baseadas em limiares de sensores  
   - Modos configuráveis (“any” ou “all”) para definir alerta geral  

3. **Pivot e alinhamento temporal**  
   - Transformação long → wide (cada sensor vira coluna)  
   - Preenchimento forward limitado para lidar com lacunas pequenas  

4. **Granularização temporal: 1 min → suavização → 30 min**  
   - Reamostragem para 1 minuto (média ou mediana)  
   - Aplicação de suavização (média móvel) para atenuar ruído de alta frequência  
   - Agregação para 30 minutos com mediana, e propagação de `warning` por máximo na janela  

5. **Cálculo do RUL (`RUL_30min`)**  
   - Para cada instante, contagem dos passos de 30 min até o próximo `warning == 1`  
   - Se não existir `warning` futuro → `NaN` ou valor máximo configurado  

6. **Geração de features temporais**  
   - Extração de: `hora`, `minuto`, `segundo`, `dia`, `dia_da_semana`, `dia_do_ano`, `semana`, `mês`, `trimestre`, `ano`, `é_fim_de_semana`, `período_dia`

7. **Escalonamento e salvamento de artefatos**  
   - Escalonadores distintos para features (`scaler_X.pkl`) e para o target (`scaler_y.pkl`)  
   - Aplicação de `MinMaxScaler` ou escalonamento similar  
   - Salvamento dos scalers para uso no forecast e inversão da escala  

**Benefícios da reestruturação:**

- Dados mais limpos e menos ruidosos  
- Ruídos de alta frequência mitigados  
- Possibilidade de capturar padrões sazonais e ciclos temporais  
- Facilidade de inversão de escala (previsões → valores reais)  
- Configurabilidade e modularidade  

## Modelo: XGBoost para previsão de RUL

**Motivação para escolha:**

- Excelente desempenho para dados tabulares  
- Capacidade de aprender interações complexas entre variáveis  
- Regularização (L1/L2) embutida para controlar overfitting  
- Produz importância de variáveis (feature importances)  
- Pode ser usado em previsões de séries com features de lags/temporal  

## Treinamento e Validação

**Notebook principal:** `xgb_rul_forecast.ipynb`

- **Dados:** `df_train_693.csv` (resultado do pré-processamento)  
- **Target:** `RUL_30min`  
- **Validação temporal:** divisão 80 % treino → 20 % teste, mantendo ordem temporal (holdout)  
- **Configuração padrão:**  
  ```text
  n_estimators = 700  
  max_depth = 7  
  learning_rate = 0.05  
  subsample = 0.9  
  colsample_bytree = 0.9  
  reg_lambda = 1.0  
  objective = "reg:squarederror"  
  random_state = 42  
  n_jobs = -1  

- Se xgboost não estiver presente, ocorre fallback para HistGradientBoostingRegressor

## Resultados e Avaliação
O notebook computa automaticamente:

    - RMSE, MAE e R² nas escalas de steps (30 min), horas e dias

    - Um DataFrame com `timestamp`, `y_true`, `y_pred` e versões dessas colunas em horas/dias

Exemplo:

```
=== Métricas (30min steps / horas / dias) ===  
RMSE: 1.405 passos | 0.70 h (00h42m) | 0.029 d  
MAE : 0.530 passos | 0.27 h (00h15m) | 0.011 d  
R²  : 0.862  
Erro relativo médio: 0.10%
```

## Forecast de Curto Prazo (2 dias)
Adicionamos uma seção com previsão multi-passo (96 intervalos de 30 min):

    - Estratégia hold-last para variáveis exógenas

    - Recalcula features temporais em cada passo futuro

    - Ajuste opcional de monotonicidade: `RUL_pred_adj` não pode subir, decresce no máximo 1 por passo

    - Bandas conformais opcionais quando `qhat` estiver definido

Saída: `xgb_rul_forecast_next_2days.csv`

## Reprodutibilidade
1. Execute o notebook de pré-processamento para gerar `df_train_693.csv` e salvar os scalers

2. Rode `xgb_rul_forecast.ipynb` para treinar, avaliar e gerar previsões

3. Para uso em produção ou forecast, carregue o modelo e os scalers (`scaler_X`, `scaler_y`), prepare os dados no mesmo pipeline, faça as previsões e aplique a inversão de escala

**Por que granularizar os dados de tempo?**
Granularizar dados e aplicar suavização/interpolação traz benefícios como:

    - Redução de ruído e instabilidades pontuais

    - Captura de padrões sazonais e ciclos diurnos/semanais

    - Uniformidade no espaçamento temporal (importante para modelos de séries com lags consistentes)

    - Melhor interpretação de features temporais (ex: hora do dia faz diferença)

    - Menor risco de janelas arbitrárias distorcendo a tendência

Essa abordagem melhora a robustez do modelo e a capacidade de generalização para previsões futuras.
