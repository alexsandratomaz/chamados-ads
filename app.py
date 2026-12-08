from flask import Flask, request
from flasgger import Swagger

# criando a aplicação flask, ou seja, nossa API
app = Flask(__name__)

# criar a interface da documentação da nossa API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})

"""
Variáveis para salvar os dados do chamado - TEMPORÁRIO
"""
chamados = []
proximo_id = 1

"""
ROTAS da APLICAÇÃO
"""

@app.get("/")
def inicio():
    """Status da API
    Verifica se a API de chamados está em funcionamento.
    ---
    tags:
      - Status
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }, 200


@app.post("/chamados")
def create_chamado():
    """Cadastrar Chamado
    Esta rota cadastra um novo chamado em memória, gera o ID sequencial e define o status inicial como aberto.
    ---
    tags:
      - Chamados
    parameters:
      - name: dados
        in: body
        required: true
        schema:
            type: object
            required: [titulo, descricao, solicitante, prioridade]
            properties:
                titulo:
                    type: string
                    example: Impressora sem conexão
                descricao:
                    type: string
                    example: A impressora não aparece na rede.
                solicitante:
                    type: string
                    example: Ana
                prioridade:
                    type: string
                    example: media
    responses:
      201:
        description: Chamado criado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
    """
    # Declara as variáveis globais
    global chamados
    global proximo_id

    dados = request.get_json()

    # Cria o chamado com id sequencial e status inicial exigidos pelo requisito
    chamado = {
        "id": proximo_id,
        "titulo": dados.get("titulo"),
        "descricao": dados.get("descricao"),
        "solicitante": dados.get("solicitante"),
        "prioridade": dados.get("prioridade"),
        "status": "aberto"
    }

    chamados.append(chamado)
    proximo_id += 1

    # Retorna o próprio chamado criado com status HTTP 201
    return chamado, 201


@app.get("/chamados")
def read_chamados():
    """Listar Chamados
    Retorna todos os chamados cadastrados em memória. Caso não existam registros, retorna uma lista vazia.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados cadastrados
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def read_chamado_by_id(chamado_id):
    """Consultar Chamado por ID
    Retorna os dados de um chamado específico a partir do seu identificador numérico.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID numérico do chamado
        example: 1
    responses:
      200:
        description: Chamado encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    # Chave exata exigida pelo requisito ("mensagem")
    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado_by_id(chamado_id):
    """Atualizar Chamado por ID
    Atualiza os campos editáveis de um chamado existente, preservando o ID original e os demais registros.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID numérico do chamado a ser atualizado
        example: 1
      - name: dados
        in: body
        required: true
        schema:
            type: object
            required: [titulo, descricao, solicitante, status, prioridade]
            properties:
                titulo:
                    type: string
                    example: Impressora sem conexão na sala 02
                descricao:
                    type: string
                    example: Cabo de rede reconectado e aguardando teste de impressão.
                solicitante:
                    type: string
                    example: Ana
                status:
                    type: string
                    example: em andamento
                prioridade:
                    type: string
                    example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão na sala 02
            descricao:
              type: string
              example: Cabo de rede reconectado e aguardando teste de impressão.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em andamento
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o cliente/usuário quer editar
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            # 2 - Obter os dados do cliente
            dados = request.get_json()

            # 3 - Atualizar os campos editáveis preservando o ID original
            chamado["titulo"] = dados.get("titulo", chamado["titulo"])
            chamado["descricao"] = dados.get("descricao", chamado["descricao"])
            chamado["solicitante"] = dados.get("solicitante", chamado["solicitante"])
            chamado["status"] = dados.get("status", chamado["status"])
            chamado["prioridade"] = dados.get("prioridade", chamado["prioridade"])

            # 4 - Retornar o chamado atualizado com HTTP 200
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado_by_id(chamado_id):
    """Excluir Chamado por ID
    Remove permanentemente um chamado em memória a partir do seu identificador numérico.
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID numérico do chamado a ser removido
        example: 1
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo na resposta)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    # 1 - Localizar o chamado que o cliente/usuário quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2 - Excluir o chamado da lista
            chamados.pop(indice)

            # 3 - Retornar HTTP 204 sem corpo
            return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404
