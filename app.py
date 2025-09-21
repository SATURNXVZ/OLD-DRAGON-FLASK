from flask import Flask
from controllers.personagem_controller import PersonagemController

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui'

# Configuração das rotas
@app.route('/')
def index():
    return PersonagemController.index()

@app.route('/criar', methods=['GET'])
def form_criacao():
    return PersonagemController.form_criacao()

@app.route('/criar', methods=['POST'])
def criar_personagem():
    return PersonagemController.criar_personagem()

# Novas rotas para escolha de atributos
@app.route('/escolher-atributos', methods=['GET'])
def escolher_atributos():
    return PersonagemController.escolher_atributos()

@app.route('/processar-atributos', methods=['POST'])
def processar_escolha_atributos():
    return PersonagemController.processar_escolha_atributos()

if __name__ == '__main__':
    app.run(debug=True)