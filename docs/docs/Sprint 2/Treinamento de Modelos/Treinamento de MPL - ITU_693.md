---
title: Treinamento de MPL - ITU_693
sidebar_position: 1
---

import useBaseUrl from '@docusaurus/useBaseUrl';

# Treinamento de MPL — ITU_693

## 1. Contexto

O objetivo do treinamento foi construir um modelo de classificação binária capaz de identificar situações de “warning” a partir dos registros históricos do recurso ITU_693.

Após as etapas de limpeza, transformação e engenharia de features (ex.: extração de hora, dia da semana e conversão de timestamp para epoch em segundos), estruturamos os dados em conjuntos de treino e validação, preservando a proporção entre classes.

## 2. Construção da Tabela de Warning (Target)

O target do modelo (coluna warning) foi criado a partir da comparação entre o dataset completo (df_ITU_693) e o dataset de alertas históricos (df_ITU_693_alert).

O processo foi:

    1. Padronizar o timestamp em ambos os datasets (converter strings em datetime UTC, remover timezone).

    2. Marcar 1 (warning) para cada linha cujo timestamp estivesse presente também no dataset de alertas.

    3. Marcar 0 (normal) para os demais casos.

Assim, a variável `warning` tornou-se a label binária utilizada no treinamento:

    - warning = 1 → situação que corresponde a alerta real.

    - warning = 0 → situação normal (sem alerta).

## 3. Primeiro Treinamento

No primeiro experimento, treinamos uma rede neural totalmente conectada (feedforward) com duas camadas ocultas (128 e 64 neurônios, ativação ReLU) e camada de saída sigmoidal para previsão binária.

A função de perda foi Binary Cross-Entropy com Logits e o otimizador utilizado foi o Adam com taxa de aprendizado inicial de 0,001.

### Problema identificado

Nos resultados iniciais, observamos que o modelo apresentava boa acurácia global, mas com desempenho desbalanceado entre as classes:

```
=== Evaluation ===
threshold       : 0.50
accuracy        : 0.9813
precision       : 0.7388
recall          : 0.9750
f1              : 0.8406
roc_auc         : 0.9905
avg_precision   : 0.7434

    confusion_matrix:
    [[485076   9074]
    [   657  25666]]

classification_report:
               precision    recall  f1-score   support

           0      0.999     0.982     0.990    494150
           1      0.739     0.975     0.841     26323

accuracy                              0.981    520473
macro avg         0.869     0.978     0.915    520473
weighted avg      0.986     0.981     0.983    520473
```

    - Para a classe majoritária (target = 0), a performance foi alta.

    - Para a classe minoritária (target = 1), a rede apresentava baixa acurácia e recall, indicando dificuldade em identificar corretamente os casos positivos.

Esse comportamento era esperado, uma vez que o dataset era fortemente desbalanceado, com muito mais exemplos da classe 0 do que da classe 1.


## 4. Estratégia de Balanceamento

Para mitigar o desbalanceamento, aplicamos oversampling inteligente apenas no conjunto de treino.

A técnica escolhida foi o `KMeansSMOTE`, uma variação do SMOTE tradicional que:

    - Cria amostras sintéticas da classe minoritária,

    - Agrupa as instâncias minoritárias em clusters antes de gerar os exemplos artificiais,

    - Permite um balanceamento mais controlado e realista, evitando gerar pontos ruidosos.

Foi configurada a taxa de 60% da classe majoritária como limite para o aumento da minoria, garantindo melhor equilíbrio sem igualar 100%.

```
                                0       1
Distribuição treino antes : [1976598  105294]
Distribuição treino depois: [1976598 1185960]
Distribuição teste        : [494150    26323]
```


## 5. Novo Treinamento com Dados Balanceados

Após o oversampling, o mesmo modelo foi treinado novamente, mas sem uso de pesos na função de perda, já que o dataset estava balanceado.

### Resultados obtidos

    - Acurácia global permaneceu em torno de 99%.

    - Recall da classe 1 aumentou significativamente, chegando a quase 98%.

    - F1-score da classe 1 subiu para ~0,94, mostrando maior equilíbrio entre precisão e recall.

    - As métricas de separação (ROC-AUC ≈ 0.9997 e PR-AUC ≈ 0.995) indicaram excelente capacidade de distinguir entre positivos e negativos.

```
=== Evaluation ===
threshold       : 0.50
accuracy        : 0.9934
precision       : 0.9002
recall          : 0.9785
f1              : 0.9377
roc_auc         : 0.9997
avg_precision   : 0.9950

confusion_matrix:
 [[491296   2854]
 [   566  25757]]
 
classification_report:
               precision    recall  f1-score   support

           0      0.999     0.994     0.997    494150
           1      0.900     0.978     0.938     26323

    accuracy                          0.993    520473
   macro avg      0.950     0.986     0.967    520473
weighted avg      0.994     0.993     0.994    520473
```

### Análise do aprendizado — Loss de Treino vs Validação

Também foi analisada a evolução do erro (loss) durante as épocas de treino e validação. A Figura 1 mostra que:

Ambas as curvas apresentam tendência de queda ao longo das épocas.

Não há divergência significativa entre train_loss e val_loss.

O comportamento indica que, nos testes iniciais, o modelo aprendeu sem sinais de overfitting, conseguindo generalizar bem para o conjunto de validação.

É importante ressaltar que essa análise foi feita considerando 10 épocas de treinamento. Assim, o resultado representa um cenário inicial de aprendizado. Para uma avaliação mais robusta, será necessário expandir o número de épocas e observar se a relação entre as curvas se mantém estável.

<div style={{ textAlign: 'center' }}> 

   <p><strong>Figura 1 – Avaliação Loss Treino vs Validação</strong></p> 
   <img src={useBaseUrl('/img/loss_train_validation.png')} 
    title="Avaliação Loss Treino vs Validação" 
    style={{ maxWidth: '100%', height: 'auto' }} /> 
   <p>Fonte: Produzido pelo grupo</p> 

</div>

## 6. Conclusão

O processo de re-treinamento com oversampling (KMeansSMOTE) foi fundamental para corrigir o viés do modelo em relação à classe majoritária.

Com essa estratégia, o modelo passou a apresentar desempenho robusto também na classe minoritária, tornando-se mais adequado para uso em cenários reais, onde detectar corretamente casos de “warning” é crítico.

Caso o leitor queira verificar os detalhes completos da análise, incluindo códigos, pré-processamentos e visualizações adicionais, o notebook utilizado está disponível em:
`2025-2A-T12-EC07-G02\notebooks\notebook_ITU_693.ipynb`.
