---
title: Análise Exploratória - ITU_415
sidebar_position: 1
---

import useBaseUrl from '@docusaurus/useBaseUrl';

# Análise Exploratória - ITU_415

## Conceito
A análise exploratória de dados (EDA) é o processo de investigar, limpar e visualizar dados para identificar padrões, inconsistências, valores ausentes e correlações relevantes. No contexto do projeto da Itubombas, essa etapa é essencial para garantir que os modelos preditivos sejam alimentados com informações confiáveis e representativas do comportamento real das motobombas.

## Contexto com Endendimento do Negócio

O objetivo do negócio é prever falhas nas motobombas para reduzir custos de manutenção corretiva e aumentar a disponibilidade das máquinas. Por isso, a EDA teve como foco:

Consolidar diferentes históricos de operação das máquinas (arquivos CSV).

Garantir a qualidade e consistência dos dados (sem duplicados ou valores inconsistentes).

Identificar padrões de comportamento dos sensores que indiquem ranges de funcionamento saudáveis ou de risco.

Fornecer insumos limpos para o desenvolvimento do modelo preditivo.


# Como a análise foi conduzida
## 1. Consolidação dos dados

Os históricos da máquina ITU-415 estavam divididos em diferentes arquivos, cada um cobrindo um período de tempo.
O primeiro passo foi juntar tudo em uma única base, para que fosse possível acompanhar o funcionamento da máquina de forma contínua e sem “quebras de linha do tempo”.

## 2. Remoção de duplicatas

Em seguida, foi feita uma checagem para verificar se havia registros repetidos. Esses registros poderiam inflar métricas ou dar a impressão de que determinados eventos aconteceram mais vezes do que realmente ocorreram.
As duplicatas foram eliminadas, garantindo que cada linha representasse uma medição única e válida.

## 3. Tratamento de valores ausentes

Depois, foi analisado se existiam valores faltantes (lacunas em algumas medições dos sensores).
Dependendo do caso:

Se o campo não era relevante ou estava quase todo vazio, foi descartado.

Se o dado era importante, avaliou-se formas de preencher (como considerar o valor médio) ou manter a ausência como um indicador de comportamento (por exemplo, quando um sensor não registra nada, isso pode também ter um significado operacional).

## 4. Análise estatística e visual

Com os dados já mais limpos, foi feita uma exploração inicial para entender padrões:

Foram analisadas distribuições dos valores dos sensores, para ver quais são os ranges normais de operação e quais pontos fogem muito do padrão (outliers).

Também foram observadas as séries temporais, ou seja, como os sensores variavam ao longo do tempo, ajudando a identificar tendências ou momentos em que a máquina entrou em risco.

Além disso, foi verificada a correlação entre variáveis. Isso mostrou se alguns sensores se movimentam juntos, indicando que podem estar medindo fenômenos relacionados.

Essas análises ajudaram a separar o que é comportamento saudável do que pode ser um indicativo de falha ou mau uso.

### 4.1 Séries temporais dos resources
A análise das séries temporais permitiu identificar padrões de uso e anomalias nos sensores. A Figura 2 mostra que o Eng_RPM apresenta picos espaçados, sugerindo que as bombas são acionadas por curtos períodos, seguidos de intervalos consideráveis de inatividade. O Fuel_L evidencia queda gradual compatível com o consumo de combustível, enquanto OIL_L e OIL_P registram variações pontuais relacionadas a condições do motor.

Nos modos de operação (Auto, Man e Stop) a alternância confirma a exclusividade de estados. Já os sensores FlexAnalogue_1 e FlexAnalogue_2 permanecem estáveis, e Starts_N e EngHT_H mostram crescimento acumulativo, refletindo partidas e tempo de operação.

Em síntese, as séries temporais revelam um padrão de uso intermitente das bombas e destacam sinais que podem antecipar falhas, fornecendo subsídios para a modelagem preditiva.

<div style={{ textAlign: 'center' }}>
  <p><strong> Figura 1 – Distribuição de valores de Eng_RPM</strong></p>
  <img 
    src={useBaseUrl('/img/series_temporais.png')}
    alt="Distribuição de valores de Eng_RPM" 
    title="Distribuição de valores de Eng_RPM" 
    style={{ maxWidth: '100%', height: 'auto' }}
  />
  <p>Fonte: Produzido pelo grupo</p>
</div>


### 4.2 Correlação entre variáveis

Por fim, com aplicação de One Hot Encoding na coluna resource e Label Encoding nas demais variáveis categóricas, foi realizada a análise de correlação.

O heatmap evidenciou baixa correlação entre a maioria dos sensores, indicando que cada variável captura aspectos distintos do funcionamento da motobomba. Destacaram-se, entretanto, correlações relevantes: 0,65 entre flag e Eng_RPM, sugerindo forte relação entre rotação do motor e falhas, e 0,33 entre flag e OIL_P, indicando possível associação de pressão de óleo a eventos críticos. Correlações negativas de baixa intensidade entre flag e os modos Auto, Man e Stop confirmam a exclusividade desses estados operacionais.

Em síntese, não foram identificados indícios de multicolinearidade significativa, o que justifica a manutenção da maior parte das variáveis no modelo. A análise ainda destacou sensores de maior relevância, como Eng_RPM e OIL_P, que devem receber atenção especial na modelagem preditiva.

<div style={{ textAlign: 'center' }}>
  <p><strong> Figura 3 – Heatmap de correlação</strong></p>
  <img 
    src={useBaseUrl('/img/matriz_correlacao.png')}
    alt="Heatmap de correlação" 
    title="Heatmap de correlação" 
    style={{ maxWidth: '100%', height: 'auto' }}
  />
  <p>Fonte: Produzido pelo grupo</p>
</div>

# Conclusão

A análise exploratória serviu para organizar, limpar e compreender os dados antes da modelagem preditiva. Ela garantiu que os registros fossem confiáveis e revelou insights sobre os ranges de operação da motobomba, pontos críticos que podem levar a falhas e a importância de certos sensores.

Com essa base sólida, o próximo passo do projeto pôde ser a criação do modelo de manutenção preditiva, com mais chances de gerar previsões úteis para o negócio.

Caso o leitor queira verificar os detalhes completos da análise, incluindo códigos, pré-processamentos e visualizações adicionais, o notebook utilizado está disponível em:
`2025-2A-T12-EC07-G02\notebooks\notebook_ITU_415.ipynb`.