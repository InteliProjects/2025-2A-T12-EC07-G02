---
title: Modelos
sidebar_position: 5
---
import useBaseUrl from '@docusaurus/useBaseUrl';

# Modelos

&emsp; Durante a sprint 3 foram desenvolvidos alguns testes com clusters, modelos de séries temporais e classificação.  
&emsp; Dentre eles, foram aplicados os algoritmos K-means, LSTM (_Long Short-Term Memory_) e GRU (_Gated Recurrent Unit_), sendo que para as séries temporais utilizamos a biblioteca TensorFlow para a construção e treinamento das redes neurais.

---

## Clusters

&emsp; Clusters são grupos formados a partir de dados que apresentam características semelhantes entre si. Essa técnica faz parte do aprendizado não supervisionado, no qual o modelo busca padrões sem que haja rótulos pré-definidos. O objetivo é segmentar os dados de forma que elementos dentro de um mesmo grupo sejam mais parecidos entre si do que com elementos de outros grupos.

### K-means
&emsp; O K-means é um dos algoritmos de clustering mais utilizados. Ele funciona definindo inicialmente um número "K" de grupos, escolhendo pontos chamados de centroides e, em seguida, distribuindo os dados de acordo com a proximidade a esses centroides. O algoritmo atualiza iterativamente os centroides até que a separação entre os grupos seja otimizada.

#### Considerações
&emsp; Para a realização dos clusters optamos por utilizar o dataframe inteiro da bomba **ITU-693**, porém no formato pivot. Nesse formato, cada item da coluna `resource` se transforma em uma nova coluna do dataframe, e conforme aquela feature em específico é atualizada, a linha dela muda enquanto o restante dos valores permanece estável.

#### Resultados
&emsp; Após aplicar o pivot e executar o modelo de K-means com o parâmetro ```K = 3```, identificamos 3 grandes grupos bem destacados.  

<p style={{textAlign: 'center'}}>Figura 1: Clusters K-means</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={useBaseUrl('/img/cluster.jpeg')} style={{width: 800}} alt="Representação visual dos clusters" />
        <br/>
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

&emsp; Analisando a fundo esses clusters conseguimos identificar que eles possuíam comportamentos distintos, mas não havia clareza sobre como essa separação traria valor direto ao parceiro de projeto. Foi a partir dessa reflexão que migramos para os modelos de séries temporais, com a aplicação de redes neurais recorrentes.

---

## Séries temporais

&emsp; Uma série temporal é um conjunto de dados coletados ao longo do tempo, geralmente em intervalos regulares. A análise de séries temporais permite identificar tendências, padrões sazonais e realizar previsões futuras com base no comportamento histórico.  

&emsp; Para esse tipo de tarefa, foram utilizados modelos de redes neurais recorrentes (RNNs) implementados com TensorFlow, que são especialmente adequados para lidar com dados sequenciais.

### LSTM (Long Short-Term Memory)

&emsp; É um tipo de rede recorrente que resolve o problema do “esquecimento” em sequências longas. O esquecimento é um fenômeno comum em redes neurais recorrentes simples (RNNs), no qual informações passadas vão sendo gradualmente perdidas à medida que novos dados são processados. Isso acontece porque, em sequências longas, os pesos da rede dão mais ênfase aos elementos mais recentes, dificultando a preservação de padrões antigos. 

&emsp; As LSTMs resolvem esse problema utilizando unidades chamadas "células de memória", que controlam quais informações devem ser armazenadas, atualizadas ou descartadas ao longo do tempo. Dessa forma, conseguem capturar padrões tanto de curto quanto de longo prazo em séries temporais.

#### Considerações
&emsp; Para treinar o modelo de LSTM também utilizamos o dataframe inteiro da bomba IT-693 no formato pivot.

#### Resultados 
&emsp; O modelo apresentou problemas de alucinação, gerando valores negativos em variáveis que só possuíam valores positivos, além de valores fora da escala do histórico. Isso inviabilizou o uso da LSTM como modelo principal.

---

### GRU (Gated Recurrent Unit)
&emsp; É uma variação mais simples e eficiente da LSTM. Assim como ela, utiliza mecanismos de portas para decidir quais informações manter ou descartar, mas com uma arquitetura mais enxuta. Isso permite treinos mais rápidos e menor uso de recursos, mantendo uma boa performance.

#### Considerações
&emsp; Para reduzir as alucinações observadas na LSTM, decidimos focar apenas na feature mais importante para o parceiro: o RPM. Todas as demais variáveis foram removidas, e utilizamos apenas o histórico de RPM para prever os próximos dias.  

&emsp; A partir dessas previsões, foi possível aplicar um modelo de classificação para prever se haveria alertas relacionados ao RPM ou não.

#### Resultados 
&emsp; O modelo conseguiu projetar valores plausíveis para os próximos 4 dias a partir da última leitura do dataframe. Essas previsões serviram como base para o modelo de classificação, garantindo maior robustez e menos distorções.  

&emsp; Entretanto, observamos que tanto o **loss** quanto o **MAE (Mean Absolute Error)** durante o treinamento estavam retornando valores próximos de `0.005`. Esse comportamento pode indicar que o modelo não está de fato aprendendo os padrões da série temporal, mas sim **memorizar valores triviais** ou estar sofrendo com problemas de escala/normalização. Também existe a possibilidade de termos definido **janelas de predição muito pequenas**, fazendo com que o erro calculado seja irrisório, mas sem capacidade de generalização.

**Próximos passos para a Sprint 4:**
- Revisar a forma de normalização e tratamento dos dados.
- Aumentar a complexidade da janela de entrada para capturar mais contexto temporal.  
- Avaliar métricas adicionais além do loss/MAE para entender melhor a performance.  

---

## Classificação

&emsp; Após obter as previsões de RPM com o modelo de séries temporais, foi desenvolvido um modelo de classificação supervisionada para identificar se ocorreriam alertas de falha ou não nas próximas leituras.

### Considerações
- **Entrada**: previsões de RPM dos próximos 4 dias.  
- **Saída**: classificação binária (alerta de falha ou operação normal).  
- **Algoritmo**: Rede neural.  
- **Dados**: rotulados a partir dos históricos de alertas fornecido pelo parceiro.  

### Métricas
&emsp; Para avaliar o desempenho dos modelos de classificação, utilizamos as seguintes métricas:

- Acurácia (96%): mede a proporção de previsões corretas em relação ao total. Apesar do valor alto, em problemas desbalanceados ela pode mascarar o desempenho para a classe minoritária (falhas).

- Precisão (classe 1 = 0.62): indica a proporção de previsões positivas corretas. Ou seja, dentre os casos que o modelo classificou como falha, 62% realmente eram falhas.

- Recall ou Sensibilidade (classe 1 = 0.70): mede a proporção de casos positivos identificados corretamente. Significa que o modelo conseguiu capturar 70% das falhas reais, reduzindo falsos negativos.

- F1-Score (classe 1 = 0.66): é a média harmônica entre precisão e recall. Serve como um equilíbrio entre capturar a maioria das falhas (recall) e evitar alarmes falsos (precisão).

- Matriz de confusão: permite visualizar os acertos e erros do modelo para cada classe. Nesse caso, a classe majoritária (0 - operação normal) apresentou ótimo desempenho, enquanto a classe minoritária (1 - falha) teve desempenho mais modesto, mas satisfatório para o contexto.

&emsp;Esses resultados mostram que o modelo tem boa capacidade de prever falhas (recall de 70%), ainda que ocasionalmente gere falsos alarmes (precisão de 62%). Isso é positivo, pois em cenários de manutenção preventiva é mais interessante errar por excesso de alerta do que deixar de identificar uma falha real.

### Resultados

&emsp; Essas análises foram fundamentais para entender como o histórico de RPM pode ser utilizado para prever riscos futuros e apoiar o parceiro de projeto em decisões de manutenção preventiva.

---

# Conclusão

&emsp; Essa abordagem se mostrou valiosa porque combina diferentes técnicas de análise para extrair o máximo de conhecimento dos dados. Enquanto o clustering permitiu uma visão exploratória inicial dos padrões de comportamento, os modelos de séries temporais trouxeram previsões consistentes do RPM, e a etapa de classificação com rede neural traduziu essas previsões em informações acionáveis sobre possíveis alertas.  
&emsp; Dessa forma, o parceiro de projeto não apenas compreende melhor o funcionamento do equipamento, mas também passa a contar com uma ferramenta preditiva que apoia a manutenção preventiva, reduzindo riscos, custos e aumentando a confiabilidade do sistema, o que contribui diretamente para o sucesso do projeto.
