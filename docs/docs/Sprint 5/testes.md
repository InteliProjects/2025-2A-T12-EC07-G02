---
title: Testes de Usabilidade
sidebar_position: 3
---

# Introdução

&emsp;Os testes de usabilidade são métodos de avaliação que permitem observar usuários reais interagindo com um produto ou sistema em um ambiente controlado. Esses testes tem o objetivo de identificar problemas de usabilidade, entender o comportamento do usuário e validar se o design atende às necessidades e expectativas do público-alvo.

&emsp;Os testes de usabilidade são fundamentais para o desenvolvimento de produtos digitais eficazes, pois:

- **Identificam problemas reais:** Revelam dificuldades que os usuários enfrentam na prática, muitas vezes não previstas pelos desenvolvedores
- **Validam decisões de design:** Confirmam se as escolhas de interface estão alinhadas com as necessidades dos usuários
- **Melhoram a eficiência:** Interfaces bem testadas reduzem tempo de aprendizado e aumentam produtividade

## Metodologia

&emsp;Para este projeto, foram conduzidos testes de usabilidade com usuários comuns para verificar a facilidade do sistema.

- **Testes moderados:** Observação direta da interação dos usuários
- **Cenários realistas:** Tarefas baseadas em situações reais de uso
- **Coleta de dados quantitativos e qualitativos:** Métricas de completude das etapas e feedback subjetivo
- **Análise de problemas:** Identificação e categorização de dificuldades encontradas

## Desenvolvimento

###  Testes

#### Tarefa 1: Fazer login

| #   | Nome     | Resultado da tarefa   | Etapa 1: Preencha o campo com o email usuario1@teste.com   | Etapa 2: Preencha o campo com a senha 123   | Etapa 3: Mudar a senha para senha própria   | Etapa 4: acessar dashboard   | Comentários/Observações                               |
|:----|:---------|:----------------------|:----------|:----------|:----------|:----------|:------------------------------------------------------|
| 1   | Sophia   | sucesso               | Certo     | Certo     | Certo     | Certo     |                                                       |
| 2   | Laura    | sucesso               | Certo     | Certo     | Certo     | Certo     |                                                       |
| 3   | Fernando | sucesso               | Certo     | Certo     | Certo     | Certo     | Deixar claro a limitação de min 8 caracteres na senha |
| 4   | Yasmin   | sucesso               | Certo     | Certo     | Certo     | Certo     |                                                       |
| 5   | Isabelle | sucesso               | Certo     | Certo     | Certo     | Certo     | Deixar claro a limitação de min 8 caracteres na senha |

---

## 2. Cadastrar uma nova bomba

| #   | Nome     | Resultado da tarefa   | Etapa 1: Entrar no dashboard de administrador    | Etapa 2: Entrar na aba de cadastro             | Etapa 3: Preencher os detalhes da bomba   | Etapa 4: Visualizar as bombas cadastradas  | Comentários/Observações                                                                           |
|:----|:---------|:----------------------|:----------|:--------------------|:----------|:----------|:--------------------------------------------------------------------------------------------------|
| 1   | Sophia   | sucesso               | Certo     | Certo               | Certo     | Certo     | Deixar mais explicito o que é o admin dashboard                                                   |
| 2   | Laura    | sucesso               | Certo     | Certo               | Certo     | Certo     | Especificar tempo médio de contratação em horas / Dar reaload na pagina e voltar a tela de bombas |
| 3   | Fernnado | sucesso               | Certo     | Certo               | Certo     | Certo     | Deixar mais claro o que é tempo médio                                                             |
| 4   | Yasmin   | sucesso               | Certo     | Certo               | Certo     | Certo     | Dificuldade em saber que só aceitavam numeros código da bomba / Encontrar dashboard de admin      |
| 5   | Isabelle | sucesso               | Certo     | Demorou a encontrar | Certo     | Certo     |                                                                                                   |

---

## Cadastrar um novo modelo

| #   | Nome     | Resultado da tarefa   | Etapa 1: Entrar no admin dashboard    | Etapa 2: Entrar na aba de cadastro de modelos   | Etapa 3: Apertar botão de adicionar modelo   | Etapa 4: Preencher detalhes do modelo   | Etapa 5: Enviar cadastro de modelo   | Comentários/Observações                   |
|:----|:---------|:----------------------|:----------|:----------|:----------|:----------|:----------|:------------------------------------------|
| 1   | Sophia   | sucesso               | Certo     | Certo     | Certo     | Certo     | Certo     |                                           |
| 2   | Laura    | sucesso               | Certo     | Certo     | Certo     | Certo     | Certo     | Dar reload na pagina ao carregar o modelo |
| 3   | Fernando | sucesso               | Certo     | Certo     | Certo     | Certo     | Certo     |                                           |
| 4   | Yasmin   | sucesso               | Certo     | Certo     | Certo     | Certo     | Certo     |                                           |
| 5   | Isabelle | sucesso               | Certo     | Certo     | Certo     | Certo     | Certo     |                                           |


#### Análise por Tarefa

| **Tarefa** | **Taxa Sucesso** | **Principais Problemas** | **Recomendações** |
|------------|------------------|---------------------------|-------------------|
| **Fazer Login** | 100% (5/5) | Limitação de senha não clara | Deixar claro a limitação de min 8 caracteres na senha |
| **Cadastrar Nova Bomba** | 100% (5/5) | Admin dashboard não explícito, tempo médio confuso, código só aceita números | Deixar mais explícito o que é admin dashboard, especificar tempo médio em horas, melhorar validação de código |
| **Cadastrar Novo Modelo** | 100% (5/5) | Necessidade de reload após cadastro | Implementar reload automático após cadastro de modelo |

#### Resumo dos Resultados

**Taxa de Sucesso Geral:** 100% (15/15 tarefas concluídas com sucesso)

**Principais Pontos de Melhoria Identificados:**
1. **Clareza nas validações:** Especificar limitações de senha e formatos aceitos
2. **Navegação:** Tornar mais explícito o que é o admin dashboard
3. **Terminologia:** Esclarecer conceitos como "tempo médio de contratação"
4. **Feedback visual:** Implementar reload automático após cadastros
 

## Conclusão

### Principais Descobertas

&emsp;Os testes de usabilidade revelaram que o sistema atende bem às necessidades básicas dos usuários e possui boa performance nas tarefas principais. No entanto, foram identificadas oportunidades significativas de melhoria, especialmente em navegação e apresentação de informações.

### Impacto nos ODS

&emsp;Os testes validaram o alinhamento do sistema com os Objetivos de Desenvolvimento Sustentável:

- **ODS 9.4:** Interface eficiente facilita modernização e eficiência operacional
- **ODS 12.5:** Monitoramento preciso contribui para redução de resíduos
- **ODS 12.a:** Tecnologia acessível fortalece capacidades sustentáveis

&emsp;Os testes de usabilidade demonstraram que o sistema desenvolvido atende o problema da ItuBombas e tem potencial para transformar a gestão de manutenção preditiva, mas precisa de refinamentos para garantir uma boa experiência do usuário. As melhorias propostas alinhadas com as necessidades reais dos usuários garantirão maior adoção e impacto positivo nos processos operacionais do parceiro.

### Referências
1. MORAN, K.; WHITENTON, A. UX Metrics and Business Value. Nielsen Norman Group, Bay State, 13 fev. 2023. Disponível em: https://www.nngroup.com/articles/ux-metrics-business-value/. Acesso em: 08 out. 2025.