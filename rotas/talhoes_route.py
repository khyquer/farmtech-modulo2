from flask import Blueprint
from servicos.talhoes_service import buscar_por_codigo, listar

talhoes_bp = Blueprint("talhoes", __name__)

@talhoes_bp.get("/talhoes")
def listar_todos():
    return {"dados": listar()}, 200


@talhoes_bp.get("/talhoes/<int:codigo>")
def obter(codigo):
    t = buscar_por_codigo(codigo)
    if not t:
        return {"mensagem": "Talhão não encontrado."}, 404
    return {"dados": t}, 200