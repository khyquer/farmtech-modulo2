import datetime
from dados.banco_memoria import leituras, talhoes, sensores

def validar_dados_leitura(data):
    if "talhao" not in data:
        return "Talhão é obrigatório."
    if "sensor" not in data:
        return "Sensor é obrigatório."
    if "valor" not in data:
        return "Valor é obrigatório."

    if data["sensor"] not in sensores:
        return "Sensor inválido."

    if not any(t["nome"] == data["talhao"] for t in talhoes):
        return "Talhão não encontrado."

    if not isinstance(data["valor"], (int, float)):
        return "Valor deve ser número."

    if data["sensor"] == "ph" and (data["valor"] < 0 or data["valor"] > 14):
        return "Valor de pH inválido."

    return None


def listar():
    return leituras

def buscar_por_id(id_leitura):
    for l in leituras:
        if l["id"] == id_leitura:
            return l
    return None

def criar(data):
    erro = validar_dados_leitura(data)
    if erro:
        return None, erro

    nova_leitura = {
        "id": len(leituras) + 1,
        "talhao": data["talhao"],
        "sensor": data["sensor"],
        "valor": data["valor"],
        "dataCriacao": datetime.datetime.now().isoformat()
    }

    leituras.append(nova_leitura)
    return nova_leitura, None

def remover(id):
    leitura = buscar_por_id(id)
    if leitura is None:
        return None
    leituras.remove(leitura)
    return leitura
