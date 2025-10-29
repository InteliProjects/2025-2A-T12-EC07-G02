---
title: LightGBM
sidebar_position: 6
---

# Modelo preditivo

&emsp; Durante a Sprint 2, foi desenvolvido uma primeira versão do modelo preditivo para predição de alertas e possíveis falhas nas bombas ItuBombas. Para o processo de tratamento de dados, engenharia de *features* e desenvolvimento do modelo, adotou-se um metódico framework para atingirmos profunda compreensão do problema de negócio e dos dados disponíveis. Para garantir que o projeto seja bem-sucedido e entregue valor real, portanto, a metodologia CRISP-DM (Cross-Industry Standard Process for Data Mining), foi utilizada.

<p style={{textAlign: 'center'}}>Figura 1: Modelo CRISP-DM</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../../../assets/crisp-dm.png").default} style={{width: 500}} alt="CRISP-DM." />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Preditiva AI. </p>

&emsp; Portanto, neste documento, encontra-se documentado o desenvolvimento da primeira versão do modelo preditivo a ser utilizado na solução ItuPumps, correspondendo às etapas de **preparação dos dados**, **modelagem/análise dos mesmos** e **avaliação do modelo**, conforme dita o framework CRISP-DM.


## Versão 1

### Preparação dos dados (CRISP-DM)

&emsp; Os dados fornecidos pela parceira ItuBombas foram cuidadosamente analisados e, após discussões a coluna *Remaining Useful Life* (RUL), que indicaria o tempo de vida útil restante para a bomba sendo analisada. Calculamos este valor através da subtração entre o *timestamp* de um alerta de mal funcionamento na base de dados, até o *timestamp* do primeiro momento "ótimo" da bomba após um antigo sinal de alerta. Desta forma, calculamos quanto tempo a bomba funcionou sem nenhum sinal de alerta. A *feature* RUL serviria como *target* para nosso modelo.

&emsp; O processo de análise, limpeza dos dados e tratamento de outliers pode ser encontrado nos *notebooks* de processamento de dados encontrados no nosso repositório GitHub, na pasta ``src``.

### Modelo preditivo LightGBM (CRISP-DM)

&emsp; O LightGBM, ou Light Gradient Boosting Machine, é um framework de gradient boosting para aprendizado de máquina. Ele se destaca pela sua velocidade e eficiência, sendo uma alternativa popular a outros algoritmos como o XGBoost. O principal objetivo do LightGBM é resolver os desafios de grandes conjuntos de dados (dada a massiva quantidade de dados recebida pelos sensores nas bombas em campo), como a alta demanda de memória e o tempo de treinamento prolongado. Definimos a coluna RUL como nossa *target* para o treinamento da primeira versão de nosso modelo.

### Avaliação (CRISP-DM) 

&emsp; A etapa de avaliação, dentro do *framework* CRISP-DM, é o momento de testar a performance do modelo em dados que ele nunca viu. As métricas de desempenho são calculadas para determinar a eficácia e a confiabilidade do nosso modelo e preprocessamento dos dados. A avaliação não se restringe a um único número; ela nos dá uma visão completa dos pontos fortes e fracos do modelo, garantindo que ele seja validado e compreendido antes de ser implantado.

&emsp; A primeira versão nosso primeiro modelo preditivo visava prever os valores da coluna RUL, conforme tratado anteriormente. Os resultados do treino do modelo foram bons, obtendo, por exemplo, 0.944 como valor da métrica R² utilizada para análise do modelo. Abaixo, apresentam os valores das métricas do LightGBM com a *feature* RUL como *target*:

- RMSE: 25.553
- MAE: 9.874
- R²: 0.944
- SMAPE: 116.538%
- Weighted Error: 564.856

&emsp; Contudo, após análise dos gráficos dos resultados produzidos pelo modelo, identificamos comportamentos incomuns na predição dos dados (a explicação detalhada sobre as anomalias identificadas pode ser encontrado no *notebook* identificado como *"modelo-lightgbm-rul-v1"*). 

&emsp; Portanto, seguindo as recomendações da metodologia CRISP-DM para desenvolvimento de projetos, retornamos à etapa anterior de preparação dos dados.



## Versão 2

### Preparação dos dados (CRISP-DM)

&emsp; Identificamos um enviesamento nos dados de treinamento da versão 1 do modelo LightGBM, na coluna RUL. O cálculo dos valores da coluna eram feitos calculando o tempo de falha entre um alerta e o primeiro valor após um alerta antecessor. Desta forma, obtíamos o valor entre as falhas de uma bomba. Porém, a identificação de um alerta em nosso banco de dados não era única para cada alerta, ou seja, em uma mesma ocorrência de alerta, poderiam haver múltiplas identificações de alertas na base de dados e impactava drasticamente nos dados de treinamento do modelo.

&emsp; Novamente preparamos os dados para treinamento do modelo, focando em agrupar múltiplos sinais de aviso em "eventos de alerta" claros, assim tendo momentos mais uniformes de alertas, e, por fim, mesclando cada evento de alerta com seu respectivo horário na tabela de telemetria da bomba 693. Estes eventos foram identificados em uma nova *feature* chamada ``tempo_ate_falh``, que posteriormente seria usada como target.

### Modelo preditivo LightGBM (CRISP-DM)

&emsp; Seguimos com a utilização do modelo LightGBM, uma vez que identificamos enviesamento na preparação dos dados, não um possível ponto fraco do modelo.

### Avaliação (CRISP-DM) 

&emsp; Por fim, seguindo a metodologia CRISP-DM, avalia-se os resultados fornecidos pelo LightGBM.

&emsp; A segunda versão de nosso modelo preditivo visava prever, portanto, os valores da coluna *tempo_ate_falh*, conforme explicado anteriormente. Os resultados do treino do modelo foram ótimos, como demonstrado abaixo: 

- RMSE: 1.400
- MAE: 0.756
- R²: 0.992
- SMAPE: 13.429%
- Weighted Error: 2.969

&emsp; As métricas apresentam resultados de performance satisfatórios e uniformes. Além disso, ao analisarmos os gráficos de predição em nossa base de dados de validação, o modelo apresenta excelente performance na identificação de falha à longo prazo, de maneira a identificar, em tempos longos (como dias), momentos próximos aos reais em ocorrências de falhas.



## Conclusão

&emsp; Concluímos essa etapa do desenvolvimento com um excelente modelo base para futuras iterações e melhorias, de maneira a valorizar a preparação dos dados e definição sólida dos próximos passos para melhoria de performance do modelo a ser utilizado, focando em identificação de melhores padrões para treino das próximas versões do LightGBM.