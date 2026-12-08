# Registro de Testes Manuais do CRUD — Swagger UI

Este documento registra a execução sequencial do roteiro de testes manuais da **API de Chamados** realizada diretamente pela interface interativa **Swagger UI** (`http://127.0.0.1:5000/apidocs/`), utilizando a especificação Swagger 2.0 (`/apispec_1.json`) gerada pelo **Flasgger**.

- **Ambiente de execução:** Servidor Flask recém-iniciado (`uv run flask --app app run --port=5000`), sem edição de código ou recarga durante a sequência.
- **Interface validada:** Tags `Status` e `Chamados` exibidas corretamente com todas as 6 operações (`GET /`, `GET /chamados`, `POST /chamados`, `GET /chamados/{chamado_id}`, `PUT /chamados/{chamado_id}`, `DELETE /chamados/{chamado_id}`).
- **IDs retornados dinamicamente na execução:** `2` (primeiro chamado) e `3` (segundo chamado), utilizados conforme o requisito de não presumir valores fixos.

---

## Resumo dos Cenários Executados

| Passo | Cenário | Operação Executada | Status Esperado | Status Observado | Resultado |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | Listar sem registros | `GET /chamados` | `200` | `200` | Sucesso |
| 2 | Cadastrar dois chamados diferentes | `POST /chamados` (2x) | `201` / `201` | `201` / `201` | Sucesso |
| 3 | Listar os chamados | `GET /chamados` | `200` | `200` | Sucesso |
| 4 | Consultar cada chamado pelo ID | `GET /chamados/2` e `GET /chamados/3` | `200` / `200` | `200` / `200` | Sucesso |
| 5 | Atualizar o primeiro chamado | `PUT /chamados/2` | `200` | `200` | Sucesso |
| 6 | Consultar os dois chamados novamente | `GET /chamados/2` e `GET /chamados/3` | `200` / `200` | `200` / `200` | Sucesso |
| 7 | Excluir o primeiro chamado | `DELETE /chamados/2` | `204` | `204` | Sucesso |
| 8 | Consultar o chamado excluído | `GET /chamados/2` | `404` | `404` | Sucesso |
| 9 | Listar novamente | `GET /chamados` | `200` | `200` | Sucesso |
| 10 | Atualizar e excluir um ID inexistente | `PUT /chamados/999` e `DELETE /chamados/999` | `404` / `404` | `404` / `404` | Sucesso |

---

## Detalhamento dos Cenários

### Passo 1 — Listar sem registros

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array JSON vazio (`[]`).
- **Status observado:** `200`
- **Resultado observado:**

  ```json
  []
  ```

- **Indicação:** **Sucesso**

---

### Passo 2 — Cadastrar dois chamados diferentes

- **Operação executada:** `POST /chamados` (duas chamadas sequenciais)
- **Resultado esperado:** HTTP `201` em ambos os cadastros, com IDs distintos e `status` inicial igual a `"aberto"`.

#### Cadastro 1

- **JSON enviado:**

  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório 02 não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }
  ```

- **Status observado:** `201`
- **Resultado observado:**

  ```json
  {
    "descricao": "A impressora do laboratório 02 não aparece na rede.",
    "id": 2,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "aberto",
    "titulo": "Impressora sem conexão"
  }
  ```

#### Cadastro 2

- **JSON enviado:**

  ```json
  {
    "titulo": "Falha no acesso ao Wi-Fi",
    "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }
  ```

- **Status observado:** `201`
- **Resultado observado:**

  ```json
  {
    "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
    "id": 3,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Falha no acesso ao Wi-Fi"
  }
  ```

- **Indicação:** **Sucesso** (ambos retornaram HTTP `201`, IDs distintos `2` e `3`, e `status: "aberto"`).

---

### Passo 3 — Listar os chamados

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array JSON contendo os dois registros cadastrados.
- **Status observado:** `200`
- **Resultado observado:**

  ```json
  [
    {
      "descricao": "A impressora do laboratório 02 não aparece na rede.",
      "id": 2,
      "prioridade": "media",
      "solicitante": "Ana",
      "status": "aberto",
      "titulo": "Impressora sem conexão"
    },
    {
      "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
      "id": 3,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Falha no acesso ao Wi-Fi"
    }
  ]
  ```

- **Indicação:** **Sucesso**

---

### Passo 4 — Consultar cada chamado pelo ID

- **Operações executadas:** `GET /chamados/2` e `GET /chamados/3`
- **Resultado esperado:** HTTP `200` e os dados correspondentes para cada ID.

#### Passo 4.1 — Consulta do primeiro chamado (`GET /chamados/2`)

- **Status observado:** `200`
- **Resultado observado:**

  ```json
  {
    "descricao": "A impressora do laboratório 02 não aparece na rede.",
    "id": 2,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "aberto",
    "titulo": "Impressora sem conexão"
  }
  ```

#### Passo 4.2 — Consulta do segundo chamado (`GET /chamados/3`)

- **Status observado:** `200`
- **Resultado observado:**

  ```json
  {
    "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
    "id": 3,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Falha no acesso ao Wi-Fi"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 5 — Atualizar o primeiro chamado

- **Operação executada:** `PUT /chamados/2`
- **JSON enviado:**

  ```json
  {
    "titulo": "Impressora sem conexão no laboratório 02",
    "descricao": "Cabo de rede substituído e teste de impressão em andamento.",
    "solicitante": "Ana",
    "status": "em andamento",
    "prioridade": "alta"
  }
  ```

- **Resultado esperado:** HTTP `200`, preservação do mesmo ID (`2`) e campos editáveis atualizados.
- **Status observado:** `200`
- **Resultado observado:**

  ```json
  {
    "descricao": "Cabo de rede substituído e teste de impressão em andamento.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Ana",
    "status": "em andamento",
    "titulo": "Impressora sem conexão no laboratório 02"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 6 — Consultar os dois chamados novamente

- **Operações executadas:** `GET /chamados/2` e `GET /chamados/3`
- **Resultado esperado:** HTTP `200` em ambos, com o primeiro chamado atualizado e o segundo preservado sem alterações.

#### Passo 6.1 — Consulta do primeiro chamado (`GET /chamados/2`)

- **Status observado:** `200`
- **Resultado observado:**

  ```json
  {
    "descricao": "Cabo de rede substituído e teste de impressão em andamento.",
    "id": 2,
    "prioridade": "alta",
    "solicitante": "Ana",
    "status": "em andamento",
    "titulo": "Impressora sem conexão no laboratório 02"
  }
  ```

#### Passo 6.2 — Consulta do segundo chamado (`GET /chamados/3`)

- **Status observado:** `200`
- **Resultado observado:**

  ```json
  {
    "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
    "id": 3,
    "prioridade": "alta",
    "solicitante": "Carlos",
    "status": "aberto",
    "titulo": "Falha no acesso ao Wi-Fi"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 7 — Excluir o primeiro chamado

- **Operação executada:** `DELETE /chamados/2`
- **Resultado esperado:** HTTP `204`, sem corpo na resposta.
- **Status observado:** `204`
- **Resultado observado:** *(corpo vazio — sem conteúdo retornado na resposta)*
- **Indicação:** **Sucesso**

---

### Passo 8 — Consultar o chamado excluído

- **Operação executada:** `GET /chamados/2`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que o chamado não foi encontrado.
- **Status observado:** `404`
- **Resultado observado:**

  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

- **Indicação:** **Sucesso**

---

### Passo 9 — Listar novamente

- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array JSON contendo apenas o segundo chamado (`id: 3`).
- **Status observado:** `200`
- **Resultado observado:**

  ```json
  [
    {
      "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
      "id": 3,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Falha no acesso ao Wi-Fi"
    }
  ]
  ```

- **Indicação:** **Sucesso**

---

### Passo 10 — Atualizar e excluir um ID inexistente

- **Operações executadas:** `PUT /chamados/999` e `DELETE /chamados/999` (seguido de verificação via `GET /chamados`)
- **Resultado esperado:** HTTP `404` em ambas as operações, sem alterar os registros existentes.

#### Tentativa de atualização (`PUT /chamados/999`)

- **JSON enviado:**

  ```json
  {
    "titulo": "Teste inexistente",
    "descricao": "Tentativa de atualização de registro inexistente.",
    "solicitante": "Teste",
    "status": "fechado",
    "prioridade": "baixa"
  }
  ```

- **Status observado:** `404`
- **Resultado observado:**

  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

#### Tentativa de exclusão (`DELETE /chamados/999`)

- **Status observado:** `404`
- **Resultado observado:**

  ```json
  {
    "mensagem": "Chamado não encontrado"
  }
  ```

#### Verificação de integridade (`GET /chamados`)

- **Status observado:** `200`
- **Resultado observado:**

  ```json
  [
    {
      "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
      "id": 3,
      "prioridade": "alta",
      "solicitante": "Carlos",
      "status": "aberto",
      "titulo": "Falha no acesso ao Wi-Fi"
    }
  ]
  ```

- **Indicação:** **Sucesso** (ambas as operações retornaram `404` e o registro restante permaneceu inalterado).

---

## Conclusão

Todos os **10 cenários** do roteiro manual pela Swagger UI foram executados com êxito (**10/10 Sucesso**), validando o comportamento completo do CRUD em memória e a documentação Swagger 2.0 gerada pelo Flasgger.
