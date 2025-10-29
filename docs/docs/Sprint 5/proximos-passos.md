---
title: Próximos Passos
sidebar_position: 5
---

&emsp; Ao fim da Sprint 5, a equipe entregou o MVP (Produto Viável Mínimo) do projeto, esse sendo uma aplicação com interface que permite ao usuário utilizar os modelos fornecidos para realizar predições sobre diferentes motobombas da empresa. Dito isso, o produto ainda pode ser aprimorado em momento futuro para torná-lo mais eficiente e conveniente para os seus usuários; Algumas dessas possibilidades de evolução foram listadas nessa página, sendo elas ideais consideradas pela equipe que não foram implementadas para essa entrega, sejam por questões de tempo ou de escopo.

---

## Modelos de Predição
&emsp; Os modelos incluídos na aplicação foram desenvolvidos dentro do período de cinco sprints, e por mais precisos que sejam, ainda vai existir a possibilidade de maior otimização, seja com mais dados de treinamento, mais iterações ou ajuste de hiperparâmetros, o que pode trazer resultados de maior precisão. Ademais, implementar funcionalidade de treinamento e retreinamento do modelo para a nuvem será extremamente benéfico, pois permitirá que esse aprimoramento do modelo ocorra de forma contínua e iterativa ao longo do tempo, assim como possibilitará o próprio usuário a ajustar o modelo de acordo com sua necessidade.

## Pipeline de Dados
&emsp; Atualmente, os dados brutos no Data Lake devem ser tratados para depois serem armazenados na Data Warehouse, para então serem utilizadas pelo modelo. A adição de um microsserviço que realiza esse tratamento periodicamente por meio de uma pipeline completará o ciclo que os dados percorrem, e tornará o armazenamento e atualização dos mesmos um processo completamente automatizado. Por mais que não foi parte do escopo da equipe para a entrega do MVP, sua implementação será extremamente benéfica e trará maior robustez e escalabilidade ao projeto.

## Interface e Experiência do Usuário
&emsp; A implementação atual do front-end foi desenvolvida para uso em computadores e displays horizontais, ausentando fator de responsividade para outros formatos de exibição. A reformulação da interface atual para torná-la responsiva permitirá o uso da aplicação em dispositivos móveis, proporcionando maior flexibilidade do usuário sobre onde e quando acessá-la. Além disso, a realização de testes de usabilidade e estudos de experiência do usuário será essencial para aprimorar o fluxo de interação e tornar a aplicação ainda mais intuitiva.

---

## Lista de Prioridade
1. Tratamento de dados automatizado por microsserviço
2. Implementar e testar treinamento/retreinamento na nuvem
3. Otimizar precisão e performance do modelo
4. Melhorar UI/UX e responsividade

## Conclusão
&emsp; Em suma, o projeto atingiu seu principal objetivo ao entregar um MVP funcional e capaz de realizar predições de forma eficiente, e as melhorias propostas representam o próximo passo natural na evolução do sistema, permitindo maior autonomia, escalabilidade e qualidade nas predições, além de uma experiência de uso mais fluida e acessível. O trabalho realizado até o momento estabelece uma base sólida para um desenvolvimento contínuo e sustentável da aplicação caso isso seja desejável, pois cada etapa de sua funcionalidade foi estruturada de forma organizada e extensivamente documentada.