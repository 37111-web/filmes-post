from models.filmes_models import filmes   
from db import db                        
from flask import make_response          

def create_filmes(filmes_data):           
    novo_filmes = filmes(                 
        titulo=filmes_data['titulo'],     
        genero=filmes_data['genero'],       
        ano=filmes_data['ano']
        duracao=filmes_data['duraçao']
        diretor=filmes_data['diretor']                                
    )
    db.session.add(novo_filmes)          
    db.session.commit()                  
    response = make_response(            
        json.dumps({                      
            'mensagem': 'filmes cadastrado com sucesso.',  
            'filmes': novo_filmes.json()   
        }, sort_keys=False)               # sort_keys=False: não ordena as chaves do dicionário quando serializa para JSON
    )
    response.headers['content-Type'] = 'application/json'  # define o cabeçalho HTTP Content-Type como application/json (informa que o corpo é JSON)
    return response                      # retorna o objeto Response para quem chamou a função (ex.: rota Flask)

