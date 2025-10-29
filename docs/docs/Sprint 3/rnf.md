---
title: Requisitos Não Funcionais
sidebar_position: 1
---

# Introdução

&emsp; Os requisitos não funcionais descrevem as qualidades e restrições que o sistema deve atender, relacionadas ao desempenho, usabilidade, segurança, confiabilidade, manutenibilidade e outros fatores que impactam a experiência do usuário e a viabilidade técnica do sistema. Eles não tratam de o que o sistema faz, como os requisitos funcionais, mas sim de como o sistema deve se comportar. (MIRANDA, 2024).


# Requisitos Não Funcionais do Projeto

## Desempenho

| RNF# | Descrição | Métrica | Critério (Mín./Alvo/Ótimo) | Método de Medição | Rastreabilidade |
|------|-----------|---------|----------------------------|-------------------|-----------------|
| RNF01 | Tempo de resposta para carregar o dashboard. | Tempo em segundos. | ≤5s / ≤3s / ≤2s | Testes de carga com 100 requisições simultâneas. | RF04 - Dashboard interativa |
| RNF02 | Latência máxima no recebimento de dados em tempo real. | Tempo em ms. | ≤200ms / ≤100ms / ≤50ms | Simulação de fluxo contínuo de dados de sensores. | RF02 - Captação em tempo real |


## Escalabilidade

| RNF# | Descrição | Métrica | Critério (Mín./Alvo/Ótimo) | Método de Medição | Rastreabilidade |
|------|-----------|---------|----------------------------|-------------------|-----------------|
| RNF03 | Quantidade máxima de bombas monitoradas simultaneamente. | Número de bombas. | 10 / 20 / 50 | Teste de estresse com simulação de diversos dispositivos. | RF01 - Múltiplos modelos |
| RNF04 | Crescimento da base de dados sem perda de desempenho. | Nº de registros suportados. | 1M / 5M / 10M | Testes de consulta em bases artificiais de diferentes tamanhos. | RF05 - Previsões de reparo |



## Segurança

| RNF# | Descrição | Métrica | Critério (Mín./Alvo/Ótimo) | Método de Medição | Rastreabilidade |
|------|-----------|---------|----------------------------|-------------------|-----------------|
| RNF05 | Armazenamento seguro de logs. | Tempo de retenção. | 6m / 1a / 2a | Verificação de configuração de persistência. | RF07 - Logs para auditoria |
| RNF06 | Resistência contra ataques. | % de ataques bloqueados. | 80% / 95% / 99% | Testes de fuzzing e pentest controlado. | RF09 - Notificações em risco |


## Disponibilidade

| RNF# | Descrição | Métrica | Critério (Mín./Alvo/Ótimo) | Método de Medição | Rastreabilidade |
|------|-----------|---------|----------------------------|-------------------|-----------------|
| RNF07 | Disponibilidade do sistema. | Uptime (%) | 95% / 98% / 99,9% | Monitoramento contínuo (Prometheus/Grafana). | RF02 - Dados em tempo real |
| RNF08 | Recuperação em caso de falha. | Tempo de recuperação (RTO). | ≤30min / ≤10min / ≤5min | Testes de recuperação em ambiente de staging. | RF09 - Notificações em risco |


## Manutenibilidade

| RNF# | Descrição | Métrica | Critério (Mín./Alvo/Ótimo) | Método de Medição | Rastreabilidade |
|------|-----------|---------|----------------------------|-------------------|-----------------|
| RNF09 | Cobertura de testes automatizados. | % de linhas cobertas. | 60% / 80% / 90% | Ferramentas de análise estática (Coverage.py, Jest). | Todos os RFs |
| RNF10 | Tempo médio para correção de bugs. | Tempo em horas. | ≤72h / ≤48h / ≤24h | Monitoramento via issues no repositório. | RF05, RF10 |


## Usabilidade

| RNF# | Descrição | Métrica | Critério (Mín./Alvo/Ótimo) | Método de Medição | Rastreabilidade |
|------|-----------|---------|----------------------------|-------------------|-----------------|
| RNF11 | Facilidade de uso da interface. | % de tarefas concluídas sem ajuda. | 70% / 85% / 95% | Testes de usabilidade com usuários finais. | RF04 - Dashboard |
| RNF12 | Acessibilidade da interface. | Conformidade WCAG. | Nível A / AA / AAA | Auditoria com ferramentas como Lighthouse. | RF04, RF08 |


## Portabilidade

| RNF# | Descrição | Métrica | Critério (Mín./Alvo/Ótimo) | Método de Medição | Rastreabilidade |
|------|-----------|---------|----------------------------|-------------------|-----------------|
| RNF13 | Compatibilidade com navegadores. | Nº de navegadores suportados. | 2 / 3 / 5 | Testes em Chrome, Edge, Firefox, Safari e Opera. | RF04, RF08 |
| RNF14 | Responsividade em dispositivos. | Resolução mínima suportada. | 1024px / 768px / 480px | Testes em diferentes breakpoints. | RF04, RF09 |



# Conclusão 

&emsp; Os requisitos não funcionais são fundamentais para garantir que o sistema seja confiável, seguro e escalável, além de oferecer uma boa experiência de uso para o cliente. A definição clara destes requisitos auxilia a equipe de desenvolvimento a antecipar restrições técnicas e garantir que a solução atenda às expectativas do parceiro em termos de qualidade e eficiência.

&emsp; &emsp; O detalhamento em categorias, métricas, critérios de aceitação e métodos de medição permite rastreabilidade direta com os requisitos funcionais que já desenvolvemos anteriormente e garante que o sistema seja validado objetivamente ao longo do desenvolvimento.  

# Referências

MIRANDA, Luiz. QUERO BOLSA. Requisitos funcionais e não funcionais: o que são, diferenças e exemplos, 27 jan. 2024. Disponível em: https://querobolsa.com.br/revista/requisitos-funcionais-e-nao-funcionais. Acesso em: 04 de Setembro de 2025.
