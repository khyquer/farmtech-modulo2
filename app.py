from flask import Flask
from rotas.talhoes_route import talhoes_bp
from rotas.leituras_route import leituras_bp
from tratamento.erros import configurar_handlers

app = Flask(__name__)

# Registrando rotas
app.register_blueprint(talhoes_bp)
app.register_blueprint(leituras_bp)

# Registrando handlers globais
configurar_handlers(app)

@app.get("/")
def home():
    return {"mensagem": "API Funcionando"}

if __name__ == "__main__":
    app.run(debug=True)
