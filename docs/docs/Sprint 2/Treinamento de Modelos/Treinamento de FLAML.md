---
title: FLAML para XGBoost
sidebar_position: 7
---

# Introdução

&emsp; O FLAML (Fast and Lightweight Auto Machine-Learning) é uma biblioteca em Python que automatiza a seleção e ajuste de modelos e hiperparâmetros, permitindo encontrar modelos de alta qualidade com poucos recursos computacionais. Neste treinamento, o objetivo do modelo foi prever o tempo restante até a próxima falha da máquina, a partir da criação de uma variável alvo derivada do timestamp em relação ao próximo evento de falha (stopped_pump = 1).

# Desenvolvimento do modelo

&emsp; Para desenvolver e treinar este modelo, a variável alvo foi definida como o tempo restante (em minutos) até a próxima falha da bomba. Essa coluna foi criada a partir da diferença entre o timestamp do registro atual e o timestamp da próxima ocorrência de falha.

 &emsp; As variáveis de entrada para o treinamento foram as colunas numéricas da base de dados pivotada. Cada categoria presente originalmente na coluna resource foi transformada em uma nova coluna numérica, permitindo ao modelo aprender as variações do equipamento com base em suas leituras. O treinamento foi realizado utilizando o FLAML em modo de regressão, limitando o tempo de execução e avaliando diferentes modelos automaticamente.

O notebook com o código comentado pode ser encontrado em (src/flaml.ipynb)


# Resultados e Avaliação

&emsp; Após a aplicação do FLAML para a previsão da variável alvo, obtivemos os seguintes resultados:

## Métricas de desempenho


- **MAE (Erro Médio Absoluto):**  44.07
- **RMSE (Raiz do Erro Quadrático Médio):**  299.85
- **R² (Coeficiente de Determinação):** 0.316

&emsp; As métricas indicam que o modelo apresenta um erro médio de 44 unidades na escala da variável alvo, com desvios maiores em casos específicos (refletidos pelo RMSE elevado). O R² sugere que cerca de 31,6% da variabilidade da variável alvo é explicada pelo modelo, indicando capacidade preditiva moderada, mas ainda espaço para melhorias.


## Melhor estimador e configuração

&emsp; O FLAML selecionou o XGBoost como melhor estimador, com a seguinte configuração de hiperparâmetros:

```
{
    'n_estimators': 1106,
    'max_leaves': 67,
    'min_child_weight': 0.9368,
    'learning_rate': 0.0337,
    'subsample': 0.9912,
    'colsample_bylevel': 0.9452,
    'colsample_bytree': 1.0,
    'reg_alpha': 0.0070,
    'reg_lambda': 1.5504
}
```

&emsp; Esses parâmetros refletem que o modelo priorizou uma profundidade moderada das árvores, alta taxa de amostragem das features, e regularização leve, buscando equilibrar a complexidade e a capacidade de generalização.

# Conclusão 

&emsp; O modelo XGBoost otimizado pelo FLAML mostrou desempenho moderado, sendo capaz de capturar parte da variabilidade da variável alvo. As métricas indicam que existem erros significativos em previsões pontuais, o que sugere que estratégias como engenharia de features, ajuste fino de hiperparâmetros ou inclusão de variáveis adicionais podem aumentar a acurácia do modelo. Apesar disso, o FLAML forneceu uma base sólida e eficiente para a construção de modelos preditivos nesta aplicação.