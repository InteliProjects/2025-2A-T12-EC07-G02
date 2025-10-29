---
title: Alterações DB
sidebar_position: 4
---

import useBaseUrl from '@docusaurus/useBaseUrl';

# Alterações no Banco de Dados

## 1. Novas Tabelas

### `model_machine`
- **Adicionada** para representar a associação entre **modelos** e **máquinas**.
- Campos:
  - `machine_id`
  - `model_id`
  - `activate` (indica se o modelo está ativo para a máquina).

---

## 2. Alterações em Tabelas Existentes

### `models`
- Antes: `id, type, timestamp, metrics, machine_type`
- Agora: `id, type, timestamp, metrics, path_model`
- **Alteração:**  
  - Removido campo `machine_type`
  - Adicionado campo `path_model` (armazena o link para o modelo disponível no supabase).

---

### `users`
- Antes: `id, name, role_id, email, hashed_password`
- Agora: `id, name, role_id, email, hashed_password, is_temp_password`
- **Alteração:**  
  - Adicionado campo `is_temp_password` (indica se o usuário precisa trocar a senha no próximo login).

---

## 3. Tabelas Inalteradas
- `predictions_made`  
- `daily_time`  
- `machines`  
- `maintenances`  
- `roles`

---

## 4. Resumo das Alterações
- Criação da tabela `model_machine` para gerenciar relação **N:N entre modelos e máquinas**.  
- Atualização da tabela `models` para suportar referência a caminho do modelo (`path_model`).  
- Inclusão de campo `is_temp_password` em `users` para controle de segurança de senhas temporárias.  
- Estrutura geral das tabelas de **manutenção, uso diário, predições e papéis** permaneceu estável.  

### Versão do Banco após alterações

<p style={{textAlign: 'center'}}>Figura 1: Diagrama ER Sprint 4</p>
<div style={{margin: 25}}>
    <div style={{textAlign: 'center'}}>
        <img src={useBaseUrl('/img/db_sprint4.png')} style={{width: 800}} alt="Representação visual dos clusters" />
        <br/>
    </div>
</div>
<p style={{textAlign: 'center'}}>Fonte: Produzida pelos Autores (2025). </p>

---
