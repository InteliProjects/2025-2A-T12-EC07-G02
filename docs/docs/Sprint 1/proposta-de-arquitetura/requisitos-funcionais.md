---
title: Requisitos Funcionais
sidebar_position: 2
---

# Requisitos Funcionais

## Conceito

&emsp; De forma geral, os requisitos funcionais são descrevem ações específicas que um sistema ou aplicação deve ser capaz de executar, Eles são as capacidades concretas e as operações que o software deve realizar para atender às necessidades e expectativas do usuário. (MIRANDA, 2024).

---

## Requisitos funcionais do projeto

| RF#  | Descrição | Classificação | 
|------|-----------|------------------| 
| RF01 | Multiplos modelos. | Essencial | 
| RF02 | Captação em tempo real dos dados das bombas. | Essencial | 
| RF03 | Identificar tempo de funcionamento diário das bombas. | Desejável |  
| RF04 | Dashboard interativa para visualização de dados das bombas. | Essencial | 
| RF05 | Apresentar previsões de possíveis reparos nas bombas. | Importante | 
| RF06 | Sistema para documentar manutenções. | Desejável | 
| RF07 | Funcionalidade de logs para auditoria. | Desejável | 
| RF08 | O sistema deve permitir exportação das análises. | Importante | 
| RF09 | O sistema deve notificar o usuário em situações de risco. | Importante | 
| RF10 | Deve ser possível retreinar o modelo. | Importante | 
 
### RF01 - Multiplos modelos.

&emsp; Para uma análise de dados eficiente em modelos preditivos, é importante que existam múltiplos modelos ajustados para diferentes fontes e tipos de dados. No caso do projeto, temos diversos modelos de bombas, cada um com características próprias. Criar um modelo específico para cada tipo de motor instalado nas bombas garante melhor desempenho e previsões mais alinhadas aos padrões de operação esperados para aquele equipamento.

### RF02 - Captação em tempo real dos dados das bombas.

&emsp; O monitoramento em tempo real dos sensores instalados nas bombas é fundamental para detectar anomalias rapidamente e antecipar possíveis falhas. Com dados atualizados instantaneamente, o sistema poderá oferecer diagnósticos e alertas mais precisos, permitindo ações preventivas.

### RF03 - Identificar tempo de funcionamento diário das bombas.

&emsp; Uma das principais dificuldades apontadas pelo parceiro de projeto é saber exatamente por quanto tempo cada bomba opera diariamente. Essa informação é relevante porque, no momento da locação, é necessário estimar o tempo médio de funcionamento para configurar o equipamento adequadamente. Ao medir o tempo real de operação, será possível identificar bombas que estão sofrendo desgaste prematuro por uso inadequado ou por estarem operando fora do dimensionamento ideal.

### RF04 - Dashboards interativas para visualização de dados das bombas.

&emsp; É essencial que os dados coletados e analisados pelo sistema sejam apresentados de forma clara e intuitiva. Para isso, devem ser desenvolvidas dashboards interativas, permitindo que o usuário visualize métricas e tendências de forma prática, facilitando a tomada de decisões.

### RF05 - Apresentar previsões de possíveis reparos nas bombas.

&emsp; Como parte do objetivo de manutenção preditiva, o sistema deve exibir previsões sobre possíveis reparos que cada bomba poderá necessitar. Além disso, o sistema deve identificar sinais de mau uso por parte do operador antes que ocorram danos irreversíveis, permitindo alertá-lo para corrigir a forma de operação. Essas funcionalidades ajudarão a reduzir custos e tempo de inatividade, possibilitando que a manutenção seja planejada com antecedência e que problemas operacionais sejam evitados.

### RF06 - Sistema para documentar manutenções.

&emsp; O sistema deverá oferecer uma funcionalidade para registrar todas as manutenções realizadas nos equipamentos. Essa documentação permitirá manter um histórico organizado, auxiliando no acompanhamento do estado de cada bomba e facilitando auditorias ou análises de desempenho.

### RF07 - Funcionalidade de logs para auditoria.

&emsp; O sistema deve registrar automaticamente todas as ações e eventos relevantes, como acesso de usuários, alterações de informações, ativações de alertas e exportações de dados. Esses registros devem conter data, hora, identificação do usuário e descrição da ação realizada. A funcionalidade de logs será essencial para fins de auditoria, rastreabilidade e segurança da informação, permitindo que qualquer alteração ou incidente seja investigado e documentado adequadamente.

### RF08 - O sistema deve permitir exportação das análises.

&emsp; As análises geradas pelo sistema deverão poder ser exportadas em formatos comuns para uso interno pela empresa parceira, facilitando a integração com outros sistemas e a elaboração de relatórios.

### RF09 - O sistema deve notificar o usuário em situações de risco.

&emsp; Para aumentar a eficiência e a segurança, o sistema deverá enviar notificações automáticas pela plataforma quando forem detectadas condições críticas. Isso garantirá que o usuário seja informado rapidamente e possa agir de forma preventiva.

### RF10 -  Deve ser possível retreinar o modelo.

&emsp; Para garantirmos a qualidade e eficiência desejada para os modelos deve ser possível retreiná-los de forma periódica para que eles estejam adequados as informações atuais de cada bomba.

## Conclusão
&emsp;A definição clara dos requisitos funcionais é fundamental para direcionar o desenvolvimento do sistema, garantindo que todas as funcionalidades sejam contempladas de acordo com as necessidades do cliente. Com uma base sólida de requisitos, o projeto poderá avançar com foco na eficiência, confiabilidade e satisfação do usuário final.

---

#### Referências:

MIRANDA, Luiz. QUERO BOLSA. Requisitos funcionais e não funcionais: o que são, diferenças e exemplos, 27 jan. 2024. Disponível em: https://querobolsa.com.br/revista/requisitos-funcionais-e-nao-funcionais. Acesso em: 13 Agosto. 2025.