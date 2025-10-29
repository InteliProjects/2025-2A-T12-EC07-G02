---
title: Proposta de Arquitetura da Solução
sidebar_position: 1
---

# Proposta de Arquitetura da Solução

## Conceito

&emsp; A proposta de arquitetura é um rascunho inicial que define a estrutura geral de um sistema, indicando seus principais componentes e suas conexões. Ela serve como um guia inicial para alinhar a visão do projeto e facilitar as validações antes do desenvolvimento detalhado. Embora ainda não contenha todos os detalhes técnicos, a proposta inicial é fundamental para orientar as próximas etapas do projeto e garantir que todos tenham uma compreensão clara da direção que será seguida.

## Visão Geral

&emsp;A arquitetura proposta pretende oferecer à Itubombas uma plataforma para visualização de dados e predição de falhas nos equipamentos em campo, além da aquisição de dados advindos diretamente do *broker* utilizado na atual infraestrutura tecnológica do parceiro. Há, ainda, o retreinamento do modelo a partir de novos dados coletados, reajustando os parâmetros de calibração do modelo preditivo com base nos atuais estados ótimos das bombas em funcionamento.

## Diagrama da Proposta de Arquitetura da Solução

&emsp; A visualização da arquitetura é exposta no diagrama abaixo:

<p style={{textAlign: 'center'}}>Figura 1: Diagrama de Arquitetura da Solução</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={require("../../../../assets/proposta_arquitetura.png").default} style={{width: 800}} alt="Proposta de Arquitetura de Solução." />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

### Fluxo principal

&emsp; O fluxo de dados principal inicia-se no *broker* de propriedade do parceiro, Itubombas, em que temos conexão diretamente via o Back-end de nossa aplicação. Uma vez coletados os dados de funcionalidade das bombas em campo, estes são preprocessados e enviados ao modelo preditivo para detecção de padrões que indicam mau uso e, potencialmente, a falha de equipamentos. Após análise dos dados, o Back-end envia os dados para armazenamento no banco de dados e, simultaneamente, recebe dados do banco de dados para os enviar ao Front-end da aplicação - que os disponibiliza para interação do usuário.

### Fluxo secundário

&emsp; A partir do Back-end de nossa aplicação, compreende-se, também, um fluxo secundário dos dados para retreinamento do modelo utilizado, de maneira atualizá-lo com dados mais atuais conforme uso e readequação das máquinas (aumenta-se a quantidade dos dados de treinamento do modelo conforme coleta). O modelo retreinado, caso tenha performance satisfatória, substitui o atual modelo sendo utilizado na aplicação.

## Referências Bibliográficas

1. BASS, L.; CLEMENTS, P.; KAZMAN, R. *Software Architecture in Practice*. Boston: Addison Wesley, 2003.

2. SHAW, M.; GARLAN, D. *Software architecture: perspectives on an emerging discipline*. Prentice-Hall, 1996.  

3. GONÇALVES, Marcelo. *Arquitetura e engenharia de software*. Medium, 2021. Disponível em: [https://medium.com/@marcelomg21/arquitetura-e-engenharia-de-software-3390030f22d3](https://medium.com/@marcelomg21/arquitetura-e-engenharia-de-software-3390030f22d3). Acesso em: 16 ago. 2025.

4. Termo de Abertura do Projeto do Inteli, TAPI. Acesso em: 16 ago. de 2025.