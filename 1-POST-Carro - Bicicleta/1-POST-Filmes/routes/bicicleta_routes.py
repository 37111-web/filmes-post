from flask import Blueprint, request                  # DE flask IMPORTAR Blueprint e request:
                                                      # - Blueprint: usado para organizar as rotas do Flask em módulos separados
                                                      # - request: objeto que contém os dados enviados na requisição HTTP

from controllers.filmes_controllers import create_filmes # DE controllers.filmes_controllers IMPORTAR create_filmes:
                                                      # função que cria um novo filmes no banco (controller)

filmes_routes = Blueprint('filmes_routes', __name__)    # Cria um Blueprint chamado "filmes_routes" (identificador),
                                                      # associado ao módulo atual (__name__), para registrar rotas do filmes

@filmes_routes.route('/filmes', methods=['POST'])       # Define a rota "/filmes" que aceita apenas requisições HTTP POST
def filmess_post():                                    # Função que será executada quando houver POST em "/filmes"
    filmes_data = request.json                         # Lê o corpo da requisição no formato JSON e armazena em filmes_data
    return create_filmes(request.json)                 # Chama a função create_filmes (controller) passando os dados recebidos
