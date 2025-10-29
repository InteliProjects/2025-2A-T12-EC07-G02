---
title: Arquitetura da solução
sidebar_position: 1
---
import useBaseUrl from '@docusaurus/useBaseUrl';

# Arquitetura da Solução

&emsp; A solução proposta foi organizada em seis grandes blocos: **Data Lake, Data Warehouse, Back-end, Banco de Dados, Modelo e Front-end**.

&emsp; A ideia inicial foi construir uma visão agnóstica de tecnologia, descrevendo como cada camada se conecta e qual papel desempenha dentro do fluxo de dados. Assim, garantimos uma arquitetura clara e completa, que depois foi detalhada com a escolha das tecnologias específicas.

---

## Visão Geral da Arquitetura (sem tecnologias)

<p style={{textAlign: 'center'}}>Figura 1: Arquitetura da Aplicação</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={useBaseUrl('/img/arquitetura_agnostica.png')} style={{width: 800}} alt="Representação visual da arquitetura da aplicação desenvolvida" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

- **Data Lake**: armazena os dados brutos recebidos, sem transformação prévia, funcionando como um grande repositório inicial.
- **Data Warehouse**: guarda os dados tratados e organizados, prontos para análises e uso em modelos preditivos.
- **Back-end**: responsável por integrar os blocos, criando serviços que conectam os dados, os modelos e a interface.
- **Banco de Dados**: concentra informações estruturadas e críticas para o funcionamento da aplicação.
- **Modelo**: aplica algoritmos de predição, como LSTM e GRU, gerando resultados a partir dos dados processados.
- **Front-end**: interface com o usuário, exibindo as informações de forma clara e acessível.
- **Bucket**: Repositório para armazenamento de modelos.

---

# Tecnologias Selecionadas

&emsp; A seguir, apresentamos as alternativas avaliadas, seus prós e contras, e a justificativa das escolhas feitas.


## Data Lake

&emsp; O Data Lake é o primeiro ponto de contato com os dados. Ele deve ser flexível para receber informações em diferentes formatos, preservando sua integridade para uso futuro.


### Tecnologias

| Tecnologia        | Pontos Positivos                                            | Pontos Negativos                                       | Escolhido |
|-------------------|-------------------------------------------------------------|-------------------------------------------------------|-----------|
| MongoDB - NoSQL   | Flexível para dados sem padrão fixo; boa escalabilidade.     | Consultas complexas podem ser mais lentas.            | ✅        |
| PostgreSQL - SQL  | Estrutura organizada e consolidada.                         | Menos indicado para dados brutos e variados.           | ❌        |

&emsp; **Decisão**: O MongoDB foi escolhido pela flexibilidade no armazenamento de dados brutos e pela escalabilidade, o que reduz o risco de perda de informação quando o formato dos dados evolui.

### Requisitos atendidos

&emsp; Com a tecnologia escolhida, o MongoDB, é possível atender os requisitos funcionais **RF02 (Captação em tempo real dos dados das bombas)** e **RF03 (Identificar tempo de funcionamento diário das bombas)**. Isso se deve à sua flexibilidade, que permite o armazenamento eficiente de dados brutos provenientes do broker em tempo real, sem a necessidade de uma estrutura pré-definida. Essa característica garante o fluxo correto e a integridade dos dados para análises futuras do tempo de funcionamento de cada bomba.

&emsp; Além disso, o MongoDB contribui para o atendimento dos requisitos não funcionais **RNF02 (Latência máxima no recebimento de dados em tempo real)**, **RNF03 (Quantidade máxima de bombas monitoradas simultaneamente)** e **RNF08 (Recuperação em caso de falha)**. Sua arquitetura e escalabilidade horizontal permitem lidar com grandes volumes de dados e altas taxas de coleta, minimizando a latência. A replicação  do MongoDB oferece mecanismos robustos para recuperação de dados e alta disponibilidade, garantindo a resiliência do sistema em caso de falhas.

## Data Warehouse

&emsp; O Data Warehouse organiza os dados tratados e estruturados, garantindo consultas rápidas e eficientes para alimentar os modelos.

### Tecnologias

| Tecnologia             | Pontos Positivos                                          | Pontos Negativos                          | Escolhido |
|------------------------|-----------------------------------------------------------|------------------------------------------|-----------|
| TimescaleDB - Séries Temporais | Excelente para trabalhar com dados temporais; otimizado para consultas rápidas. | Documentação mais restrita. | ✅        |
| PostgreSQL - SQL       | Estável e bem consolidado.                                | Consultas temporais mais pesadas. | ❌        |
| MongoDB - NoSQL        | Flexível para armazenar.                                  | Consultas temporais mais complexas. | ❌        |

&emsp; **Decisão**: O TimescaleDB foi escolhido por atender diretamente ao contexto do projeto, garantindo melhor desempenho em consultas e análises preditivas.

### Requisitos atendidos

&emsp; Utilizando a tecnologia escolhida, o TimescaleDB, é possível atender os requisitos funcionais **RF02 (Captação em tempo real dos dados das bombas)**, **RF03 (Identificar tempo de funcionamento diário das bombas)**, **RF04 (Dashboard interativa para visualização de dados das bombas)**, **RF08 (O sistema deve permitir exportação das análises)** e **RF10 (Deve ser possível retreinar o modelo)**. O TimescaleDB é otimizado para séries temporais, o que permite armazenar e consultar dados de bombas de forma eficiente, suportando a captação em tempo real e a identificação do tempo de funcionamento. Sua capacidade de processar grandes volumes de dados históricos rapidamente é fundamental para alimentar dashboards interativas, gerar análises exportáveis e fornecer dados para o retreinamento do modelo. 

&emsp; Além disso, contribui para o atendimento dos requisitos não funcionais **RNF01 (Tempo de resposta para carregar o dashboard)**, **RNF04 (Crescimento da base de dados sem perda de desempenho)** e **RNF08 (Recuperação em caso de falha)**. A otimização para consultas temporais garante um carregamento rápido do dashboard, e sua arquitetura permite o crescimento da base de dados sem diminuição significativa de desempenho. A capacidade de backup e restauração do PostgreSQL, no qual o TimescaleDB é construído, assegura a recuperação em caso de falha.


## Back-end

&emsp; O Back-end conecta os diferentes blocos, sendo essencial para o fluxo de dados entre o Data Warehouse, o Back-end, os modelos e o Front-end.

## Tecnologias

| Tecnologia        | Pontos Positivos                                      | Pontos Negativos                      | Escolhido |
|-------------------|-------------------------------------------------------|--------------------------------------|-----------|
| FastAPI - Python  | Fácil de aprender, rápido para criar APIs e com bom desempenho. | Menos recursos prontos que frameworks maiores. | ✅        |
| Flask - Python    | Simples e bastante difundido.                          | Já utilizado antes, queríamos aprender algo novo. | ❌        |
| Django - Python   | Completo e robusto.                                    | Excesso de recursos para o objetivo. | ❌        |
| Express - TS      | Popular em JavaScript.                                 | Exigiria mudança de linguagem base.  | ❌        |
| NestJS - TS       | Modular e estruturado.                                 | Curva de aprendizado maior.          | ❌        |

&emsp; **Decisão**: O FastAPI foi escolhido por unir simplicidade e bom desempenho, sendo suficiente para as necessidades sem comprometer a escalabilidade.

### Requisitos atendidos

&emsp; Por meio do uso da tecnologia selecionada, o FastAPI, é possível atender os requisitos funcionais **RF04 (Dashboard interativa para visualização de dados das bombas)**, **RF05 (Apresentar previsões de possíveis reparos nas bombas - COMUNICAÇÃO COM O MODELO)**, **RF06 (Sistema para documentar manutenções)**, **RF07 (Funcionalidade de logs para auditoria)**, **RF08 (O sistema deve permitir exportação das análises)**, **RF09 (O sistema deve notificar o usuário em situações de risco)** e **RF10 (Deve ser possível retreinar o modelo)**. O FastAPI, com sua alta performance e facilidade de criação de APIs, atua como o orquestrador central, conectando o Front-end com o Data Warehouse e o Modelo. Ele permite a construção de endpoints eficientes para entregar dados ao dashboard, integrar com o modelo preditivo para exibir previsões, gerenciar a documentação de manutenções, registrar logs de auditoria, facilitar a exportação de análises e enviar notificações. 

&emsp; Por outro lado, o FastAPI contribui para o atendimento dos requisitos não funcionais **RNF01 (Tempo de resposta para carregar o dashboard)**, **RNF03 (Quantidade máxima de bombas monitoradas simultaneamente)**, **RNF05 (Armazenamento seguro de logs)**, **RNF06 (Resistência contra ataques)**, **RNF07 (Disponibilidade do sistema)** e **RNF09 (Cobertura de testes automatizados)**. Sua arquitetura assíncrona garante respostas rápidas e robustez, mesmo com múltiplas bombas. A integração com ferramentas de segurança e a facilidade para implementar testes automatizados reforçam a segurança e a manutenibilidade do sistema, enquanto a escalabilidade do framework suporta a disponibilidade.


## Banco de Dados

&emsp; O Banco de Dados mantém informações estruturadas, de fácil acesso e essenciais para o funcionamento contínuo da aplicação.

### Tecnologias

| Tecnologia        | Pontos Positivos                                        | Pontos Negativos | Escolhido |
|-------------------|---------------------------------------------------------|-----------------|-----------|
| PostgreSQL - SQL  | Maduro, seguro, confiável e de fácil integração.        | Nenhum relevante. | ✅        |

&emsp; **Decisão**: O PostgreSQL foi escolhido pela confiabilidade e pelo equilíbrio entre simplicidade e robustez, sem riscos relevantes para o projeto.

### Requisitos atendidos

&emsp; Por meio do PostgreSQL no banco de dados, é possível atender os requisitos funcionais **RF06 (Sistema para documentar manutenções)** e **RF07 (Funcionalidade de logs para auditoria)**. Sua natureza relacional e a capacidade de definir esquemas rígidos garantem a integridade e a organização dos dados de manutenção e dos logs de auditoria, facilitando consultas e relatórios. 

&emsp; Além disso, o PostgreSQL atende aos requisitos não funcionais **RNF05 (Armazenamento seguro de logs)**, **RNF07 (Disponibilidade do sistema)** e **RNF08 (Recuperação em caso de falha)**. Ele oferece recursos avançados de segurança, como controle de acesso baseado em funções, criptografia de dados e integridade transacional, essenciais para o armazenamento seguro de informações sensíveis. A alta disponibilidade é garantida por meio de opções de replicação e clustering, enquanto os mecanismos robustos de backup e recuperação asseguram a recuperação de dados em caso de falhas, minimizando o tempo de inatividade.


## Modelo

&emsp; O modelo é o núcleo da análise preditiva. Ele aplicará algoritmos como LSTM e GRU para gerar previsões com base nos dados temporais. Neste momento, ainda não foi definida a ferramenta exata, pois a escolha dependerá da análise exploratória e das métricas de desempenho aplicadas.

### Tecnologias

| Tecnologia              | Pontos Positivos                                | Pontos Negativos                         | Escolhido |
|-------------------------|-------------------------------------------------|-----------------------------------------|-----------|
| TensorFlow - Python     | Muito usado em deep learning; alta performance. | Complexo de implementar.                 | ❌        |
| PyTorch - Python        | Flexível e com ampla documentação.              | Maior curva de aprendizado.              | ❌        |
| Scikit-learn - Python   | Fácil de usar; ótimo para modelos clássicos.    | Limitado em arquiteturas mais avançadas. | ❌        |

&emsp; **Decisão**: A escolha final será feita após os testes com diferentes arquiteturas (LSTM, GRU, etc.), priorizando desempenho e aderência às métricas definidas.

### Requisitos atendidos

&emsp; Embora a ferramenta exata para o Modelo ainda esteja em fase de definição, a abordagem de aplicar algoritmos como LSTM e GRU é fundamental para atender aos requisitos funcionais **RF05 (Apresentar previsões de possíveis reparos nas bombas)** e **RF10 (Deve ser possível retreinar o modelo)**. A capacidade de processar dados temporais e identificar padrões complexos é base desses tipos de algoritmos de Deep Learning, permitindo a geração de previsões precisas sobre a necessidade de reparos e a detecção de anomalias. A possibilidade de retreinar o modelo é importante para garantir que ele se adapte a novas condições de operação e dados, mantendo sua relevância e precisão ao longo do tempo. 

&emsp; Em relação aos requisitos não funcionais, a escolha de um framework robusto (como TensorFlow ou PyTorch) e a otimização dos modelos contribuirão para o atendimento de **RNF01 (Tempo de resposta para carregar o dashboard)**, garantindo que as previsões sejam disponibilizadas rapidamente. A escalabilidade dos modelos, que será considerada na escolha final, apoiará o **RNF03 (Quantidade máxima de bombas monitoradas simultaneamente)** e o **RNF04 (Crescimento da base de dados sem perda de desempenho)**.

## Front-end

&emsp; O Front-end é a interface com o usuário, onde as informações são exibidas de forma clara e acessível, permitindo a interação direta com os resultados do modelo.

### Tecnologias

| Tecnologia           | Pontos Positivos                                           | Pontos Negativos               | Escolhido |
|----------------------|------------------------------------------------------------|--------------------------------|-----------|
| NextJS - TypeScript  | Estrutura de rotas automática, flexível, boa documentação. | Mais complexo de configurar.   | ✅        |
| ReactJS - TypeScript | Familiaridade prévia da equipe.                            | Rotas precisam ser manuais.    | ❌        |

&emsp; **Decisão**: O NextJS foi escolhido por otimizar a estrutura do front-end, simplificando rotas e garantindo maior organização do projeto.

### Requisitos atendidos

&emsp; O NextJS, como tecnologia de Front-end, contribui significativamente para o atendimento dos requisitos funcionais **RF04 (Dashboard interativa para visualização de dados das bombas)**, **RF05 (Apresentar previsões de possíveis reparos nas bombas)**, **RF08 (O sistema deve permitir exportação das análises)** e **RF09 (O sistema deve notificar o usuário em situações de risco)**. Sua capacidade de renderização no lado do servidor e geração de sites estáticos permite a criação de dashboards interativas e de alto desempenho, que podem exibir previsões e análises de forma eficiente. A flexibilidade do NextJS facilita a integração com APIs de back-end para buscar dados e apresentá-los ao usuário, além de permitir a implementação de funcionalidades de exportação e exibição de notificações.

&emsp; Além disso, o NextJS é base para o atendimento dos requisitos não funcionais **RNF01 (Tempo de resposta para carregar o dashboard)**, **RNF06 (Resistência contra ataques)**, **RNF07 (Disponibilidade do sistema)**, **RNF09 (Cobertura de testes automatizados)**, **RNF11 (Facilidade de uso da interface)**, **RNF12 (Acessibilidade da interface)**, **RNF13 (Compatibilidade com navegadores)** e **RNF14 (Responsividade em dispositivos)**. A otimização de performance nativa do NextJS, como o carregamento de imagens e a divisão de código, garante um tempo de resposta rápido para o dashboard. A segurança é reforçada pela menor superfície de ataque em aplicações estáticas. A alta disponibilidade vem da natureza de aplicações web modernas. A estrutura modular facilita a implementação de testes automatizados. A flexibilidade na construção de componentes e a vasta gama de bibliotecas de UI/UX permitem criar interfaces intuitivas e acessíveis.

## Bucket

&emsp; O Bucket atua como repositório central para os modelos de predição utilizados na solução. Ele garante o armazenamento seguro, versionamento e recuperação dos modelos, permitindo que o Back-end selecione e carregue a versão mais adequada para cada cenário. Essa camada é fundamental para dar suporte ao processo de atualização e retreinamento dos modelos, sem interromper o funcionamento do sistema.

### Tecnologias

| Tecnologia        | Pontos Positivos                                                   | Pontos Negativos                          | Escolhido |
|-------------------|--------------------------------------------------------------------|-------------------------------------------|-----------|
| Supabase Storage  | Open source, fácil integração com PostgreSQL, APIs simples, custo reduzido. | Menor maturidade que provedores consolidados. | ✅        |
| AWS S3 - Cloud    | Alta disponibilidade, escalabilidade e versionamento nativo.      | Custo associado e dependência da AWS.     | ❌        |

&emsp; **Decisão**: O **Supabase Storage** foi escolhido por oferecer integração nativa com o PostgreSQL (já utilizado no projeto), simplicidade no gerenciamento de objetos e custo reduzido em comparação com soluções mais robustas de nuvem. Além disso, sua API intuitiva facilita a manipulação dos modelos preditivos pelo Back-end, mantendo a solução mais coesa e econômica.

### Requisitos atendidos

&emsp; O uso do Supabase Storage no Bucket permite atender aos requisitos funcionais **RF05 (Apresentar previsões de possíveis reparos nas bombas)** e **RF10 (Deve ser possível retreinar o modelo)**. Ele viabiliza o armazenamento de diferentes versões de modelos preditivos, possibilitando que o sistema utilize a versão mais recente ou volte a versões anteriores em caso de necessidade. Além disso, garante a persistência dos modelos durante o processo de retreinamento, assegurando a continuidade da operação sem perdas.  

&emsp; No campo dos requisitos não funcionais, o Bucket atende **RNF04 (Crescimento da base de dados sem perda de desempenho)**, **RNF07 (Disponibilidade do sistema)** e **RNF08 (Recuperação em caso de falha)**. Sua escalabilidade garante o aumento do número de modelos sem impacto significativo no desempenho, enquanto sua integração com a infraestrutura já existente assegura maior disponibilidade e menor complexidade operacional.

## Docker

  Para garantir portabilidade, escalabilidade e isolamento, todos os blocos da arquitetura — **Data Lake, Data Warehouse, Back-end, Banco de Dados, Modelo, Front-end e Bucket** — estão sendo executados em **containers Docker**. Essa abordagem permite que cada componente funcione de forma independente, com suas próprias dependências e configurações, reduzindo conflitos entre ambientes e facilitando a manutenção.

  O uso de containers traz diversos benefícios para a solução:

- **Isolamento**: cada serviço roda em seu próprio ambiente, evitando interferência entre bibliotecas ou versões de software.
- **Portabilidade**: os containers podem ser executados em qualquer máquina que tenha Docker, garantindo consistência entre desenvolvimento, testes e produção.
- **Escalabilidade**: é possível escalar individualmente cada bloco da arquitetura conforme a demanda, sem afetar os outros serviços.
- **Facilidade de implantação**: o processo de deployment se torna mais simples e reprodutível, uma vez que a configuração de cada serviço está contida no container.
- **Manutenção simplificada**: atualizações ou modificações podem ser feitas em um container específico sem impactar o restante do sistema.

  Dessa forma, a utilização do Docker fortalece a robustez, flexibilidade e eficiência da arquitetura, permitindo que a solução seja mantida e expandida de forma ágil e segura.

---
# Arquitetura atual

&emsp; Com todas as tecnologias escolhidas garantimos uma estrutura e funcionalidades ideais para nossa solução, sendo assim a arquitetura final da ficou da seguinte maneira:

<p style={{textAlign: 'center'}}>Figura 1: Arquitetura final da aplicação</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={useBaseUrl('/img/arquitetura_final.png')} style={{width: 800}} alt="Representação visual da arquitetura da aplicação desenvolvida" />
        <br />
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

---

## Conclusão

&emsp; A arquitetura proposta apresenta uma solução completa, modular e escalável, alinhando cada camada aos objetivos funcionais e não funcionais do projeto. A adoção de tecnologias adequadas para cada bloco, combinada com a utilização do Docker, garante isolamento, portabilidade e facilidade de manutenção, tornando o sistema mais robusto e confiável.

&emsp; O Data Lake e o Data Warehouse permitem o armazenamento eficiente de dados brutos e estruturados, enquanto o Back-end atua como orquestrador central, integrando os serviços e possibilitando comunicação eficiente entre Front-end, Banco de Dados, Modelo e Bucket. O Modelo possibilita análises preditivas avançadas, o Front-end oferece uma interface intuitiva e acessível, e o Bucket assegura versionamento e persistência dos modelos, suportando o retreinamento e a continuidade operacional.

&emsp; Dessa forma, a solução não apenas atende integralmente aos requisitos do projeto, mas também proporciona uma base sólida para futuras evoluções, facilitando escalabilidade, manutenção e adaptação a novas demandas do sistema.