---
title: Escalabilidade do Sistema
sidebar_position: 5
---

# Escalabilidade do Sistema

### Escalabilidade baseada em `model_machine`

&emsp; A tabela ``model_machine`` é o ponto que organiza a relação entre máquinas e modelos, permitindo que o sistema cresça de forma controlada e sem mudanças diretas na API.

- Relaciona cada `machine_id` a um `model_id` e ao `path_model` correspondente.
- Permite ativar ou desativar vínculos entre máquina e modelo (`activate = True/False`).
- Possibilita trocar modelos sem alterar o código da API, apenas atualizando o banco de dados.

&emsp; Com isso, é possível:
- Incluir novas máquinas de forma simples.
- Suportar múltiplos modelos em paralelo.
- Evoluir e manter o sistema sem rebuild da aplicação.



### Endpoint de Predição `/predict/{machine_id}`

&emsp; O endpoint de predição abstrai toda a lógica de escolha e execução de modelos. Ele recebe apenas o `machine_id` como entrada, e segue o seguinte fluxo:

1. API consulta na tabela `model_machine` qual modelo está ativo para aquela máquina.  
2. Busca os dados recentes do Data Warehouse (`get_x_days_for_machine`).  
3. Monta um payload contendo:  
   - `machine_id`  
   - `path_model`  
   - `data` (timestamp + features numéricas).  
4. Envia o payload para a API de modelos (`api-modelo:8005/predict`).  
5. Processa a resposta, calcula o RUL em horas e grava no histórico (`prediction_made`).  



### Cache Local de Modelos

&emsp; A API de modelos** implementa cache no diretório `./models_cache`. O funcionamento é o seguinte:

- Se o modelo **já estiver armazenado localmente, ele é carregado direto do cache.  
- Se o modelo não existir no cache, ele é baixado do bucket (Supabase), salvo em disco e reutilizado em chamadas futuras.  

&emsp; Vantagens:
- Reduz acessos desnecessários ao bucket.
- Diminui a latência nas predições.
- Evita dependência de rede para modelos já baixados.



### Fluxo de uma Requisição de Predição

&emsp; O diagrama abaixo resume o processo:

```mermaid
sequenceDiagram
    participant C as Cliente
    participant API as API Principal
    participant DB as Banco (model_machine & DW)
    participant AM as API de Modelos
    participant Cache as Cache Local
    participant ML as Modelo ML

    C->>API: POST /predict/{machine_id}
    API->>DB: Consulta model_machine e dados DW
    API->>AM: Envia payload (machine_id, path_model, data)
    AM->>Cache: Verifica se modelo está em cache
    alt Modelo em cache
        Cache-->>AM: Retorna modelo
    else Modelo não em cache
        AM->>Cache: Baixa modelo do bucket e salva
    end
    AM->>ML: Executa predição
    ML-->>AM: Retorna resultados
    AM-->>API: Predições prontas
    API->>DB: Salva em prediction_made
    API-->>C: Retorna resultado final
```

&emsp; Passo a passo:

1. Cliente faz `POST /predict/{machine_id}`.  
2. API principal consulta a tabela `model_machine` para obter o `path_model`.  
3. API busca os dados da máquina no Data Warehouse.  
4. API principal envia payload para a API de modelos.  
5. API de modelos verifica cache local: carrega ou baixa o modelo.  
6. Modelo roda a predição.  
7. Resultado retorna para a API principal.  
8. Predição é salva em `prediction_made` e enviada ao cliente.  


### Conclusão

&emsp; Com a tabela `model_machine`, novas máquinas e modelos podem ser integrados sem alterações na API, enquanto o uso de `cache local` reduz a latência e minimiza dependências externas. Além disso, o registro das predições em `prediction_made` assegura rastreabilidade e consistência, fortalecendo a da solução como um todo, tornando a aplicação escalável.



