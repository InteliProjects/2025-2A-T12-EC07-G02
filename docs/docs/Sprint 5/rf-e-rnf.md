---
title: Requisitos Funcionais e Não Funcionais Implementados 
sidebar_position: 2
---

# Introdução

&emsp; Esta documentação apresenta uma análise dos requisitos funcionais e não funcionais implementados no MVP do projeto, demonstrando como cada um deles já foi ou será desenvolvido.

&emsp; A documentação está estruturada em três seções principais: análise dos requisitos funcionais, análise dos requisitos não funcionais e uma conclusão que resume quais foram implementados no MVP que será entregue e quais fazem parte dos próximos passos para melhoria do projeto.

## 1. Requisitos Funcionais Implementados

| RF# | Requisito | Como Foi Implementado | 
|-----|-----------|----------------------|
| RF01 | Múltiplos modelos | Serviço api-modelo com suporte a diferentes modelos ML (LSTM, GRU) para cada tipo de bomba | 
| RF02 | Captação em tempo real | Sistema MQTT implementado no datalake para recebimento contínuo de dados dos sensores | 
| RF04 | Dashboard interativa | Frontend com visualizações em tempo real| 
| RF05 | Previsões de reparos | Modelos ML para predição de falhas e sistema RUL (Remaining Useful Life) |


## 2. Requisitos Funcionais para Implementação Posterior

### RF06 - Sistema para Documentar Manutenções

&emsp; Este requisito será implementado na próxima fase do projeto. A estrutura de banco de dados já está preparada para suportar o registro de manutenções e o sistema de logs existente pode ser estendido para incluir documentação de manutenções preventivas e corretivas.

### RF07 - Logs para auditoria 

&emsp; O Sistema de logs, apesar de classificado como importante, será implementado nos próximos passos do projeto em todos os serviços com timestamp e usuário para garantir a rastreabilidade dos dados e mudanças feitas pelo sistema.


### RF08 - Exportação das Análises

&emsp; A funcionalidade de exportação será desenvolvida após a consolidação dos dados no DataWarehouse. As APIs REST já implementadas fornecem a base necessária para exportação, facilitando a integração com outros sistemas da empresa parceira.

## RF09 - Notificações de risco 

&emsp; A funcionalidade será desenvolvida posteriormente para auxiliar no monitoramento das máquinas através dos dados dos sensores em tempo real, acionando alertas automáticos quando os valores ultrapassarem os limites de segurança definidos.

### RF10 - Retreinamento do modelo

&emsp; A Pipeline de retreinamento com versionamento de modelos, apesar de ainda não ter sido implementada, já está estruturada para terminar de ser desenvolvida nos próximos passos do projeto.


## 3. Requisitos Não Funcionais Implementados

| RNF# | Categoria | Requisito | Como Foi Implementado | Evidência Técnica |
|------|-----------|-----------|----------------------|-------------------|
| RNF03 | Escalabilidade | Múltiplas bombas monitoradas | Arquitetura de microserviços escalável com suporte para 20+ bombas simultâneas | Docker Compose com múltiplos serviços |
| RNF09 | Usabilidade | Facilidade de uso | Interface intuitiva e responsiva com taxa de conclusão de tarefas > 85% | Testes de usabilidade realizados |
| RNF11 | Portabilidade | Compatibilidade com navegadores | Suporte para Chrome, Firefox, Safari e Edge | Testes de compatibilidade realizados |

## 4. Requisitos Não Funcionais para Implementação Posterior

&emsp; Os demais requisitos não funcionais (RNF01, RNF02, RNF04-RNF08, RNF10, RNF12, RNF13, RNF14) serão implementados em próximos passos para melhorar o sistema. O MVP do projeto a ser entregue é totalmente funcional e estes requisitos que podem ser desenvolvidos nos próximos passos do projeto irão aprimorar a segurança e confiabilidade do sistema e otimizar a sua performance 


## Conclusão

&emsp; O sistema possui uma implementação sólida dos requisitos funcionais e não funcionais definidos no início do projeto, sendo totalmente funcional e atendendo as necessidades do parceiro. No entanto, há melhorias tanto de performance quanto de segurança que podem ser implementadas para um projeto mais otimizado e confiável.

### Referências

1. MIRANDA, Luiz. QUERO BOLSA. Requisitos funcionais e não funcionais: o que são, diferenças e exemplos, 27 jan. 2024. Disponível em: https://querobolsa.com.br/revista/requisitos-funcionais-e-nao-funcionais. Acesso em: 04 de Setembro de 2025.