def configurar_handlers(app):

  @app.errorhandler(404)
  def nao_encontrado(e):
      return {"erro": "Recurso não encontrado."}, 404

  @app.errorhandler(500)
  def erro_interno(e):
      return {"erro": "Erro interno no servidor."}, 500
