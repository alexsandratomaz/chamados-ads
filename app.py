from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)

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
    """Rota inicial da aplicação"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """Salva o chamado"""
    global chamados
    global proximo_id

    chamado = request.get_json()

    # Adiciona id e status inicial exigidos pelo requisito
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    chamados.append(chamado)
    proximo_id += 1

    # Retorna o próprio chamado criado com status HTTP 201
    return chamado, 201


@app.get("/chamados")
def get_chamados():
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    # Chave exata exigida pelo requisito ("mensagem")
    return {"mensagem": "Chamado não encontrado"}, 404