---
title: XGBoost 
sidebar_position: 6
---

# Introdução

&emsp; Neste modelo, o objetivo foi prever o **Remaining Useful Life (RUL)** das bombas utilizando dados pivotados de sensores. Aqui foi utilizado **XGBoost Regressor**, que é um algoritmo de boosting de árvores de decisão, conhecido por sua alta performance em tarefas de regressão com dados tabulares.  

&emsp; A variável alvo (`RUL`) foi construída a partir da coluna `stoped_pump`. Para cada timestamp, o RUL representa o tempo (em segundos) até a próxima ocorrência de falha (`stoped_pump = 1`).  

# Desenvolvimento do modelo


&emsp; A base de dados foi pivotada para transformar cada categoria da coluna `resource` em uma coluna numérica separada, permitindo ao modelo capturar variações específicas de cada sensor. O dataset final foi preenchido utilizando **forward fill** para lidar com valores ausentes e, em seguida, as linhas com valores faltantes foram removidas.  

&emsp; As variáveis de entrada (`X`) foram todas as colunas pivotadas de sensores, enquanto a coluna `RUL` foi usada como variável alvo (`y`). A divisão em treino e teste seguiu a ordem temporal dos dados, garantindo uma consistência sequencial.  

&emsp; O modelo XGBoost foi configurado com:
- 300 árvores (`n_estimators=300`)  
- Taxa de aprendizado de 0.05 (`learning_rate=0.05`)  
- Profundidade máxima de 6 (`max_depth=6`)  
- Amostragem de 80% para cada árvore e cada coluna (`subsample=0.8`, `colsample_bytree=0.8`)  

&emsp; O treinamento permitiu que o modelo aprendesse relações não-lineares entre os sensores e o tempo até falha, produzindo previsões contínuas de RUL.

O notebook com o código comentado pode ser encontrado em (src/modelo2-xgboost.ipynb)

# Resultados e Avaliação

&emsp; O modelo foi avaliado utilizando métricas clássicas de regressão:

- **MSE (Erro Quadrático Médio):**  432.511,50  
- **MAE (Erro Médio Absoluto):**  112,51  
- **RMSE (Raiz do Erro Quadrático Médio):**  657,66  
- **R² (Coeficiente de Determinação):**  -2,29  

&emsp; O valor negativo de R² indica que o modelo não conseguiu capturar bem a variação do RUL na base de teste, apresentando desempenho pior que um modelo que simplesmente prediz a média.  

&emsp; Apesar das métricas não ideais, o modelo fornece uma estimativa inicial de RUL que pode ser aprimorada com mais dados, engenharia de features e ajuste de hiperparâmetros. O modelo ainda permite planejamento de manutenção preventiva e pode servir como base para futuros refinamentos.
