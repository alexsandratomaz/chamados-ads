# Sistema de Gerenciamento de Chamados — API REST

> Aplicação construída como parte das atividades práticas da disciplina de Programação para Web, ofertada no curso superior de Análise e Desenvolvimento de Sistemas da Universidade Federal do Cariri (UFCA).

**Instituição:** Universidade Federal do Cariri (UFCA)  
**Curso:** Análise e Desenvolvimento de Sistemas  
**Disciplina:** Programação para Web  
**Professor:** Jair Alencar  
**Tutora:** Mônica Paz  
**Estudante:** Maria Alexsandra Tomaz  
**Entrega:** Semana 02

---

## 1. Objetivo do Projeto

Construir uma API REST voltada para o suporte técnico de uma equipe de TI, possibilitando o registro de ocorrências e o acompanhamento das demandas de atendimento. O projeto é desenvolvido de forma progressiva, acompanhando os conteúdos práticos abordados nas aulas da disciplina.

### Histórico de Evolução

- **Semana 01:** Configuração inicial do ambiente Python com o microframework **Flask** e o gerenciador **uv**. Nesta etapa, foi estabelecida a comunicação básica cliente-servidor via protocolo HTTP e formato JSON na rota principal (`GET /`), sem armazenamento de registros.
- **Semana 02:** Expansão da API com a criação das rotas responsáveis pelo **registro de novos chamados** (`POST /chamados`), pela **listagem geral** (`GET /chamados`) e pela **busca individual por ID** (`GET /chamados/{id}`). Os dados permanecem armazenados temporariamente em memória principal (utilizando estruturas nativas do Python, como listas e dicionários), ainda sem integração com banco de dados.

---

## 2. Estrutura do Repositório

```text
├── src/
│   └── chamados_ads/
│       └── __init__.py # Pacote base criado na inicialização do projeto pelo uv
├── .gitignore          # Lista de arquivos e pastas desconsiderados pelo controle de versão Git
├── .python-version     # Especificação da versão do interpretador Python adotada
├── LICENSE             # Termos de licenciamento do código-fonte
├── README.md           # Documentação do projeto, guia de instalação e referência da API
├── app.py              # Arquivo principal contendo a instância Flask, dados em memória e rotas
├── pyproject.toml      # Configurações do projeto e listagem de dependências
└── uv.lock             # Registro exato das versões dos pacotes instalados
```

---

## 3. Instalação das Dependências

Antes de prosseguir, verifique se o **Python** e a ferramenta **[uv](https://docs.astral.sh/uv/)** estão devidamente configurados no seu ambiente de desenvolvimento.

1. Faça o clone do repositório para sua máquina ou ambiente de trabalho e entre no diretório:
   ```bash
   git clone https://github.com/alexdaysonufca/chamados-ads.git
   cd chamados-ads
   ```
   *(Lembre-se de ajustar a URL acima caso esteja utilizando o endereço do seu próprio repositório pessoal.)*

2. Sincronize e instale os pacotes necessários respeitando rigorosamente as versões travadas no `uv.lock`:
   ```bash
   uv sync --locked
   ```

---

## 4. Como Executar a Aplicação

### No GitHub Codespaces (acesso via rede/porta encaminhada)
Para subir o servidor Flask permitindo conexões externas através da porta `5000`:
```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

### Em Máquina Local
Caso esteja rodando o projeto diretamente no seu computador:
```bash
uv run flask --app app run --port=5000
```

Com o servidor ativo, a API responderá no endereço base `http://localhost:5000`.

---

## 5. Endpoints Disponíveis

A comunicação com os endpoints ocorre integralmente via **JSON**, retornando o cabeçalho `Content-Type: application/json`.

| Método HTTP | Endpoint | Funcionalidade | Códigos de Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica a disponibilidade e o status ativo da API. | `200 OK` |
| `POST` | `/chamados` | Registra um novo chamado em memória, gerando um `id` numérico sequencial e definindo o `status` padrão como `"aberto"`. | `201 Created` |
| `GET` | `/chamados` | Lista todos os chamados armazenados atualmente (retorna `[]` caso não haja registros). | `200 OK` |
| `GET` | `/chamados/{id}` | Recupera os detalhes de um único chamado a partir do seu identificador (`id`). | `200 OK` / `404 Not Found` |

---

## 6. Exemplos de Uso

### 6.1. Testar a Rota Principal (`GET /`)

- **Via Navegador Web:** abra `http://localhost:5000/` (ou clique no link gerado na aba **Portas** para a porta `5000` no Codespaces).
- **Via Linha de Comando (`curl`):**
  ```bash
  curl -i http://localhost:5000/
  ```

**Retorno Esperado (`200 OK`):**
```json
{
  "mensagem": "API de chamados em funcionamento"
}
```

### 6.2. Registrar um Novo Chamado (`POST /chamados`)

**Exemplo de chamada com `curl`:**
```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Falha no acesso ao Wi-Fi",
    "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
    "solicitante": "Carlos",
    "prioridade": "alta"
  }'
```

**Payload Enviado (JSON):**
```json
{
  "titulo": "Falha no acesso ao Wi-Fi",
  "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```

**Retorno Esperado (`201 Created`):**
```json
{
  "id": 1,
  "titulo": "Falha no acesso ao Wi-Fi",
  "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
  "solicitante": "Carlos",
  "prioridade": "alta",
  "status": "aberto"
}
```

### 6.3. Obter Todos os Chamados (`GET /chamados`)

**Exemplo de chamada com `curl`:**
```bash
curl -i http://localhost:5000/chamados
```

**Retorno Esperado (`200 OK`):**
```json
[
  {
    "id": 1,
    "titulo": "Falha no acesso ao Wi-Fi",
    "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
    "solicitante": "Carlos",
    "prioridade": "alta",
    "status": "aberto"
  }
]
```
*(Se nenhum registro tiver sido inserido anteriormente, a resposta será uma lista vazia: `[]`.)*

### 6.4. Buscar um Chamado Específico (`GET /chamados/{id}`)

**Exemplo de chamada com `curl`:**
```bash
curl -i http://localhost:5000/chamados/1
```

**Retorno Esperado para ID existente (`200 OK`):**
```json
{
  "id": 1,
  "titulo": "Falha no acesso ao Wi-Fi",
  "descricao": "O computador da sala 04 não consegue obter endereço IP na rede.",
  "solicitante": "Carlos",
  "prioridade": "alta",
  "status": "aberto"
}
```

**Retorno Esperado para ID inexistente (`404 Not Found`):**
```json
{
  "mensagem": "Chamado não encontrado"
}
```