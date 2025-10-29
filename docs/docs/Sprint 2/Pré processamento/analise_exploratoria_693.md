---
title: Análise Exploratória ITU-693
sidebar_position: 2
---

## Crisp-DM
&emsp; Para o desenvolvimento do projeto foi utilizado o framework CRISP-DM (Cross-Industry Standard Process for Data Mining), um modelo amplamente empregado em projetos de ciência de dados. Esse framework organiza o ciclo de vida desses projetos em seis fases principais: entendimento do negócio, entendimento dos dados, preparação dos dados, modelagem, avaliação e implantação.  

&emsp; As etapas são conduzidas de forma cíclica e iterativa, permitindo revisitas sempre que novas descobertas surgem. Seu principal diferencial é ser independente de indústria, ferramenta ou aplicação, funcionando como um guia estruturado e flexível que garante o alinhamento entre objetivos de negócio e ações técnicas, promovendo maior adaptabilidade ao longo do projeto.

## Limpeza

&emsp; Com os dados em mãos, iniciou-se a etapa de entendimento, que consiste em analisar as colunas e identificar os tipos de valores presentes em cada uma delas. O dataframe considerado nesta documentação corresponde à bomba ITU-693, cujas principais colunas são:  

- **timestamp**: único para cada linha;  
- **motor_pump**: indica de qual bomba o dado foi extraído;  
- **resource**: especifica a variável monitorada (ex.: RPM, tensão da bateria etc.);  
- **value**: valor registrado pelo sensor ou variável correspondente.  

&emsp; Durante o entendimento dos dados, observa-se que a coluna motor_pump é redundante, pois possui apenas um único valor (ITU-693). Portanto, essa coluna pode ser descartada na etapa de limpeza.

&emsp; Antes de prosseguir para análises mais aprofundadas, é necessário garantir que não existam valores duplicados ou ausentes. Para isso, foram aplicadas as funções ```dropna()``` e ```drop_duplicates()```, responsáveis por remover linhas com valores nulos ou repetidos.

<p style={{textAlign: 'center'}}>Figura 1: Remoção de duplicatas e valores ausentes</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../../../assets/na_and_duplicates.png").default} style={{width: 800}} alt="Dados de linhas duplicadas e sem valores." />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

&emsp; Após essa limpeza, comparando os resultados antes e depois da aplicação das funções, identificou-se que, de um total de ```4.385.856 linhas```, havia ```1.182 linhas``` com valores faltantes e ```1.673.277 linhas``` duplicadas. Assim, restaram ```2.711.397 linhas``` efetivamente utilizáveis para a construção dos modelos.

&emsp; Prosseguindo para a análise da principal coluna, resource, identificou-se a seguinte lista de itens distintos: Auto, Bat_V, Char_V, Cool_T, Eng_RPM, Fuel_Con, Fuel_L, Man, Oil_L, Oil_P, Recalque, Starts_N, Stop, Succao, Ion

&emsp; Aprofundando a análise, os valores de cada resource foram explorados por meio da função ```describe()```, que retorna estatísticas descritivas fundamentais para compreender a distribuição dos dados. São elas:  

- **count**: número de valores não nulos presentes na coluna (quantidade efetiva de observações válidas);  
- **mean**: média aritmética dos valores, utilizada como medida de tendência central;  
- **std (standard deviation)**: desvio padrão, que indica o grau de dispersão dos valores em relação à média. Quanto maior, mais espalhados estão os dados;  
- **min**: menor valor encontrado na coluna, útil para detectar possíveis outliers ou limites inferiores;  
- **25% (1º quartil)**: valor abaixo do qual se encontram 25% das observações, representando a borda inferior da dispersão dos dados;  
- **50% (mediana ou 2º quartil)**: valor central da distribuição, ou seja, metade dos dados está abaixo dele e metade acima. É menos sensível a outliers do que a média;  
- **75% (3º quartil)**: valor abaixo do qual estão 75% das observações, representando a borda superior da dispersão;  
- **max**: maior valor observado na coluna, também útil para identificar outliers ou limites superiores.  

&emsp; Essas estatísticas permitem não apenas compreender a amplitude dos dados, mas também identificar a concentração e a variabilidade dos valores. Dessa forma, tornam-se essenciais para a etapa de limpeza e para a identificação de padrões anômalos que possam comprometer os modelos.

<p style={{textAlign: 'center'}}>Figura 2: Informações dos dados antes da normalização</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../../../assets/describe_pre_clean.png").default} style={{width: 800}} alt="Análise dos dados antes da normalização." />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

&emsp; Os resultados revelaram valores extremamente altos, chegando a ser representados em notação científica. Em casos específicos, foram encontrados registros na ordem de 2 bilhões, algo incomum para sensores de máquinas.  

&emsp; Após discussões com o parceiro de projeto, concluiu-se que esses valores ocorrem somente quando a máquina está completamente desligada. Dessa forma, a solução adotada foi normalizar o dataframe criando uma nova coluna que indica quando a bomba está parada. Essa normalização foi feita utilizando os valores anômalos como referência, em conjunto com as informações da variável "Stop", permitindo zerar tais registros sem perder a informação de que a máquina estava inoperante.  

&emsp; Com essa normalização, obtivemos uma descrição mais consistente e realista dos dados, adequada para o uso nos modelos posteriores.

<p style={{textAlign: 'center'}}>Figura 3: Informações dos dados normalizados</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../../../assets/describre_pos_clean.png").default} style={{width: 800}} alt="Análise dos dados normalizados." />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

&emsp; Para encerrar o tratamento dos dados, optou-se por "pivotar" o dataframe. Esse processo consiste em transformar cada variável presente em resource em uma coluna independente, atualizando seus valores ao longo do tempo. Esse formato facilita a análise, uma vez que cada variável passa a ser diretamente acessível como uma coluna, permitindo correlações mais claras, maior eficiência em consultas e preparação mais adequada para a modelagem.

## Possíveis features

&emsp; Depois do tratamento inicial, o grupo discutiu a seleção das melhores features para treinar os modelos e concluiu que todas as variáveis presentes são relevantes para o desenvolvimento do projeto. Isso se deve ao fato de que, por se tratar de bombas hidráulicas, quanto mais informações tivermos sobre seu funcionamento, mais precisas serão as previsões de falhas.  

&emsp; Além disso, muitas variáveis estão diretamente relacionadas. Um exemplo é a relação entre Eng_RPM (rotações por minuto) e Recalque (pressão ou vazão de saída da bomba), que devem ser analisadas em conjunto para compreender o comportamento real do equipamento. Assim, a decisão foi manter o maior número de variáveis possível.

## Matriz de correlação

&emsp; Após o tratamento, foi gerada a matriz de correlação entre as variáveis do dataframe pivotado. Essa análise permite identificar relações diretas e indiretas entre as variáveis, além de servir como base para a seleção de features relevantes para os modelos.  

<p style={{textAlign: 'center'}}>Figura 4: Matriz de correlação</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../../../assets/correlacao.png").default} style={{width: 800}} alt="Matriz de correlação entre variáveis." />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

### Hipóteses

&emsp; Com base na matriz de correlação e na análise dos sensores, foram levantadas as seguintes hipóteses:  

1. **Eng_RPM, Recalque, Fuel_Con, Cool_T e Oil_P estão altamente correlacionados (≈ 0.97–0.99).**  
   - Hipótese: falhas podem ocorrer em cenários de alta rotação contínua, que sobrecarregam múltiplos sistemas ao mesmo tempo.  

2. **Succao apresenta forte correlação negativa com Eng_RPM, Cool_T e Fuel_Con (≈ -0.88 a -0.89).**  
   - Hipótese: baixos valores de sucção em condições de alta rotação podem indicar cavitação ou obstrução na entrada da bomba.  

3. **Oil_L possui forte relação com Succao (≈ 0.84).**  
   - Hipótese: baixos níveis de óleo podem reduzir a eficiência de sucção e comprometer o desempenho hidráulico.  

4. **Oil_P aumenta junto com Cool_T, Eng_RPM e Fuel_Con (≈ 0.96–0.99).**  
   - Hipótese: a pressão do óleo pode servir como indicador antecipado de sobrecarga do motor.  

5. **Stop apresenta correlação negativa com variáveis de operação (≈ -0.89 a -0.95).**  
   - Hipótese: os valores anômalos registrados confirmam os momentos de desligamento, validando o uso da variável *stopped_pump* para normalização.  

6. **stopped_pump tem correlação negativa moderada com variáveis operacionais (≈ -0.32).**  
   - Hipótese: essa coluna pode ser utilizada como indicador robusto para separar períodos de inatividade de períodos ativos sem comprometer os demais dados.  

## Conclusão

&emsp; A análise exploratória dos dados da bomba ITU-693 permitiu compreender a estrutura inicial do dataset, realizar a limpeza necessária e identificar padrões anômalos. Após a remoção de valores ausentes, duplicados e a normalização dos registros incorretos, o dataset tornou-se mais consistente e pronto para ser utilizado em modelos de predição. A decisão de pivotar os dados se mostrou essencial para facilitar tanto a análise quanto a modelagem, enquanto as hipóteses levantadas servirão como guia para os experimentos futuros.