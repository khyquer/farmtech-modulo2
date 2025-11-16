import datetime
from dados.banco_memoria import talhoes

# ------------------------
# Validações
# ------------------------
def validar_dados_talhao(data):
    if "nome" not in data:
        return "Campo 'nome' é obrigatório."
    if "cultura" not in data:
        return "Campo 'cultura' é obrigatório."
    return None


# ------------------------
# Serviço
# ------------------------
def listar():
    return talhoes

def buscar_por_codigo(codigo):
    for t in talhoes:
        if t["codigo"] == codigo:
            return t
    return None

def criar(data):
    erro = validar_dados_talhao(data)
    if erro:
        return None, erro

    novo_codigo = len(talhoes) + 1

    novo_talhao = {
        "codigo": novo_codigo,
        "nome": data["nome"],
        "cultura": data["cultura"],
        "dataCriacao": datetime.datetime.now().isoformat(),
        "dataAtualizacao": datetime.datetime.now().isoformat()
    }

    talhoes.append(novo_talhao)
    return novo_talhao, None

def atualizar(codigo, dados):
    talhao = buscar_por_codigo(codigo)
    if talhao is None:
        return None

    if "nome" in dados:
        talhao["nome"] = dados["nome"]

    if "cultura" in dados:
        talhao["cultura"] = dados["cultura"]

    talhao["dataAtualizacao"] = datetime.datetime.now().isoformat()
    return talhao

def remover(codigo):
    talhao = buscar_por_codigo(codigo)
    if talhao is None:
        return None
    talhoes.remove(talhao)
    return talhao
