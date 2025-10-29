---
title: FLAML para AUTOML
sidebar_position: 8
---

# Desenvolvimento do Modelo

&emsp; Para desenvolver e treinar este modelo, a variável alvo foi definida como o número de dias até a ocorrência do próximo alerta. Essa coluna foi criada a partir da diferença entre o timestamp atual e o timestamp do próximo evento registrado na base de alertas.

&emsp; As variáveis de entrada utilizadas foram todas as colunas numéricas da base de dados diária já consolidada e pivotada. O processo de preparação incluiu limpeza dos dados, com substituição de valores infinitos, imputação de valores ausentes em features e exclusão de linhas sem valores válidos para a variável alvo.  

&emsp; O treinamento foi realizado utilizando o **FLAML** em modo de regressão, aplicando **validação cruzada temporal (TimeSeriesSplit)** com cinco folds. Esse procedimento garantiu que cada modelo fosse treinado em dados históricos e avaliado em dados futuros, respeitando a ordem temporal dos eventos.  

---

# Resultados e Avaliação

&emsp; Após a aplicação do FLAML, obtivemos os seguintes resultados médios ao longo dos cinco folds de validação temporal:

## Métricas de desempenho

- **MAE (Erro Médio Absoluto):** 13.73  
- **RMSE (Raiz do Erro Quadrático Médio):** 15.05  
- **R² (Coeficiente de Determinação):** -22.38  

&emsp; As métricas indicam que o modelo apresenta erro médio de aproximadamente 13 dias na previsão do próximo alerta. O RMSE mais elevado mostra que há desvios significativos em alguns casos específicos. O valor negativo de R² sugere que os modelos testados não foram capazes de capturar adequadamente a variabilidade do alvo em relação à média, o que aponta para baixa capacidade preditiva no estado atual.  

---

## Melhor estimador e configuração

&emsp; Durante os folds, os modelos mais frequentemente selecionados como melhores estimadores foram **XGBoost (limitdepth)**, **Extra Trees** e **LightGBM**, variando conforme o conjunto de treino e teste. O melhor desempenho individual foi obtido no **fold 1 com XGBoost**, apresentando **MAE ≈ 10.93** e **RMSE ≈ 12.44**.  

&emsp; Essa variação entre os estimadores sugere que nenhum algoritmo se destacou de forma consistente em todos os cenários de treino e teste, reforçando a necessidade de ajustes adicionais na engenharia de features e na formulação do problema.  

---

# Conclusão

&emsp; Os resultados demonstram que, embora o AutoML tenha testado diferentes algoritmos e encontrado boas configurações em cenários específicos (como o XGBoost no primeiro fold), o desempenho geral ainda é limitado. O erro médio em dias até o próximo alerta é elevado para aplicações práticas, e o R² negativo indica que os modelos não estão generalizando bem.  

&emsp; Para aprimorar o desempenho, os próximos passos são:  
- Investir em **engenharia de features temporais** (lags, médias móveis, sazonalidade).  
- Considerar **modelos especializados em séries temporais**.  
- Ajustar hiperparâmetros com maior foco em **regularização** e **capacidade de generalização**.  

&emsp; Apesar das limitações atuais, o uso do FLAML provou ser útil para explorar rapidamente diferentes algoritmos e fornecer uma base sólida de experimentação para iterações futuras.  