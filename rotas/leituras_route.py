from flask import Blueprint, request
from servicos.leituras_service import listar, buscar_por_id, criar, remover

leituras_bp = Blueprint("leituras", __name__)

@leituras_bp.get("/leituras")
def listar_leituras():
    return {"dados": listar()}

@leituras_bp.get("/leituras/<int:id_leitura>")
def obter(id_leitura):
    leitura = buscar_por_id(id_leitura)
    if leitura is None:
        return {"mensagem": "Leitura não encontrada."}, 404
    return {"dados": leitura}

@leituras_bp.post("/leituras")
def criar_leitura():
    dados = request.get_json()
    nova, erro = criar(dados)
    if erro:
        return {"mensagem": erro}, 400
    return {"dados": nova}, 201

@leituras_bp.delete("/leituras/<int:id_leitura>")
def deletar(id_leitura):
    apagada = remover(id_leitura)
    if apagada is None:
        return {"mensagem": "Leitura não encontrada."}, 404
    return {"dados": apagada}, 200