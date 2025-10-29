---
title: Arquitetura do Sistema
sidebar_position: 2
---

import useBaseUrl from '@docusaurus/useBaseUrl';

# Introdução
  &emsp; Mary Shawn [(SHAW, 1989)](#referências) foi uma das primeiras pessoas a reconhecer a necessidade de uma abstração maior no desenvolvimento da estrutura de uma aplicação digital de escala moderada ou maior, promovendo a organização dos subsistemas no nível de arquitetura do software.   
  &emsp; A arquitetura é o **desenho estrutural de um sistema**, que descreve seus componentes, suas interações e os fluxos de dados, com intuito de trazer mais clareza do funcionamento do sistema como um todo, tanto para traçar os objetivos e exigências durante a fase de desenvolvimento, assim como facilitar a compreensão e entendimento para futuras manutenções ou adição à aplicação.  
  &emsp; A atual arquitetura proposta integra um fluxo de dados desde a coleta via **MQTT Broker**, passando por camadas de armazenamento, transformação, previsão com modelo de Machine Learning e disponibilização via APIs para consumo em **front-end** desenvolvido pela equipe ou em uma **aplicação pré-existente**.

---

# Estrutura Principal

<p style={{textAlign: 'center'}}>Figura 1: Arquitetura da Aplicação</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={useBaseUrl('/img/arquitetura_aplicacao.png')} style={{width: 800}} alt="Representação visual da arquitetura da aplicação desenvolvida" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

## Entrada de Dados
- **Broker MQTT**  
  Fonte dos dados que serão coletados em tempo real. Acesso disponibilizado pela empresa parceira.

- **Recebedor MQTT**  
  Microsserviço em *Python* que recebe os dados do broker e os armazena no **Data Lake**. As informações de acesso devem ser especificadas no arquivo .env.

- **Data Lake**  
  Base de dados NoSQL (não relacional), implementada com *MongoDB*. Cada mensagem é persistida em sua forma inalterada (RAW) de forma a manter o histórico completo, em caso que o processo de transformação dos dados seja modificado não haja perda dos dados anteriores. É atualmente executado em um contêiner *Docker* próprio.

---

## Transformação de Dados
- **Transformador de dados**  
  Microsserviço em *Python* responsável por periodicamente processar os dados brutos do Data Lake. Normaliza, limpa e organiza os registros, e estrutura os dados para análise e predição. Os dados transformados são enviados para o **Data Warehouse**.

- **Data Warehouse**  
  Base de dados SQL (relacional), implementada com *TimescaleDB (extensão para séries temporais do PostgreSQL)*. Responsável por armazenar dados processados e prontos para análise. Também roda em um contêiner *Docker*.

---

## Processamento e Interação do Usuário
- **Back-end**  
  Desenvolvido em *Python* e *FastAPI*. Responsável por requisitar os dados da **Data Warehouse** e levá-los ao **modelo preditivo**, expondo APIs para retornar esses dados processados ao **Front-end** ou a outra aplicação já existente. Ademais, gerencia as informações do usuário, as armazenando em uma base de dados própria **User Data**. Roda em um contêiner *Docker* próprio.
- **User Data**  
  Base de dados SQL (relacional) em *PostgreSQL* responsável por armazenar os dados dos usuários, como informações de login e permissões. Parte essencial do back-end pois garante segurança dos dados sensíveis da aplicação, e apenas disponibiliza o acesso a pessoal autorizado. Também executado em contêiner *Docker* próprio.
- **Modelo Preditivo**  
  Serviço implementado em Python e FastAPI responsável por receber os dados do *Back-end* e retornar as predições requisitadas. Inclui os diferentes modelos preditivos desenvolvidos, que podem ser chamados por meio de suas rotas correspondentes. Também executado em contêiner *Docker* próprio.
- **Front-end**  
  Meio por qual o usuário final irá interagir com a aplicação. Não estritamente obrigatório para o funcionamento, uma vez que as rotas da API do Back-end estão disponíveis caso seja mais vantajosa a implementação dos modelos preditivos em uma aplicação já existente. O serviço de front-end desenvolvido pela equipe faz uso da biblioteca *React* para a exibição.
---

## Tecnologias Utilizadas
- **MQTT** → comunicação de dados.  
- **MongoDB** → Data Lake (dados brutos).  
- **TimescaleDB/PostgreSQL** → Data Warehouse e User Data.  
- **Python** → serviços de ingestão, transformação, back-end e modelo preditivo.
- **FastAPI** → comunicação entre serviços em diferentes partes da aplicação.
- **AWS** → implantação de maior parte dos serviços desenvolvidos.
- **React** → interface e exibição no Front-end.
- **Vercel** → implantação do Front-end.
- ***Docker*** → conteinerização de todos os serviços.  

---

## Fluxo Resumido
1. Dados chegam pelo **Broker MQTT**.  
2. O **Recebedor MQTT** armazena no **Data Lake**.  
3. O **Transformador de dados** processa e envia ao **Data Warehouse**.  
4. O **Back-end** conecta-se ao **User Data**, ao **Data Warehouse** e ao **modelo preditivo**.  
5. APIs expõem os resultados para o **Front-end** ou em uma **aplicação pré-existente**.

## Referências

SHAW, Mary. Larger scale systems require higher-level abstractions. In: Proceedings of the 5th international workshop on Software specification and design (IWSSD ’89). New York: Association for Computing Machinery, 1989. Disponível em https://dl.acm.org/doi/10.1145/75199.75222. Acesso em: 13 set. 2025.