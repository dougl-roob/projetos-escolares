from flask import Blueprint, jsonify, request
import os
from model.jogo import Jogo
from dao.jogoDAO import JogoDAO

UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

jogo_bp = Blueprint('jogo', __name__)

class JogoController:
    def __init__(self):
        self.__dao = JogoDAO()

    def adicionar_jogo(self, titulo, desenvolvedor, ano, genero, sinopse,
                      idioma, plataforma, classificacao, avaliacao, imagem=None):
        novo_jogo = Jogo(titulo, desenvolvedor, ano, genero, sinopse,
                        idioma, plataforma, classificacao, avaliacao, imagem)
        novo_jogo.marcar_como_destaque()
        id_jogo = self.__dao.inserir_jogo(novo_jogo)
        return id_jogo
    
    def listar_jogos(self):
        return self.__dao.listar_jogos()
    
    def listar_destaques(self):
        return self.__dao.listar_destaques()
    
    def buscar_jogo(self, id):
        return self.__dao.buscar_jogo(id)

    def buscar_jogos_por_titulo(self, titulo):
        return self.__dao.buscar_jogos_por_titulo(titulo)

    def buscar_jogos_por_filtros(self, filtro):
        return self.__dao.buscar_jogos_por_filtros(filtro)
    
    def editar_jogo(self, id, titulo, desenvolvedor, ano, genero, sinopse,
                   idioma, plataforma, classificacao, avaliacao, imagem=None, destaque=False):
        jogo_editado = Jogo(titulo, desenvolvedor, ano, genero, sinopse,
                           idioma, plataforma, classificacao, avaliacao, imagem, id)
        if destaque:
            jogo_editado.marcar_como_destaque()
        return self.__dao.editar(jogo_editado)
    
    def remover_jogo(self, id):
        return self.__dao.excluir(id)
    
    def marcar_destaque(self, id):
        return self.__dao.marcar_destaque(id)
    
    def remover_destaque(self, id):
        return self.__dao.remover_destaque(id)

controller = JogoController()

@jogo_bp.route('/api/jogos', methods=['GET'])
def api_listar_jogos():
    jogos = controller.listar_jogos()
    return jsonify([jogo.to_dict() for jogo in jogos])

@jogo_bp.route('/api/jogos', methods=['POST'])
def api_criar_jogo():
    data = request.form.to_dict()
    titulo = data.get('titulo')
    desenvolvedor = data.get('desenvolvedor')
    ano = data.get('ano')
    genero = data.get('genero')
    sinopse = data.get('sinopse')
    idioma = data.get('idioma')
    plataforma = data.get('plataforma')
    classificacao = data.get('classificacao')
    avaliacao = data.get('avaliacao')
    imagem = None
    if 'imagem' in request.files:
        file = request.files['imagem']
        if file and allowed_file(file.filename):
            filename = file.filename
            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)
            imagem = filename
    if not all([titulo, desenvolvedor, ano, genero, sinopse, idioma, plataforma, classificacao, avaliacao]):
        return jsonify({'error': 'Campos obrigatórios faltando'}), 400
    try:
        id_jogo = controller.adicionar_jogo(titulo, desenvolvedor, ano, genero, sinopse, idioma, plataforma, classificacao, avaliacao, imagem)
        return jsonify({'id': id_jogo, 'message': 'Jogo criado'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@jogo_bp.route('/api/jogos/<int:id>', methods=['GET'])
def api_detalhes_jogo(id):
    jogo = controller.buscar_jogo(id)
    if jogo:
        return jsonify(jogo.to_dict())
    return jsonify({'error': 'Jogo não encontrado'}), 404

@jogo_bp.route('/api/jogos/<int:id>', methods=['PUT'])
def api_atualizar_jogo(id):
    data = request.form.to_dict()
    titulo = data.get('titulo')
    desenvolvedor = data.get('desenvolvedor')
    ano = data.get('ano')
    genero = data.get('genero')
    sinopse = data.get('sinopse')
    idioma = data.get('idioma')
    plataforma = data.get('plataforma')
    classificacao = data.get('classificacao')
    avaliacao = data.get('avaliacao')
    destaque = data.get('destaque') == '1'
    imagem = None
    if 'imagem' in request.files:
        file = request.files['imagem']
        if file and allowed_file(file.filename):
            filename = file.filename
            os.makedirs(UPLOAD_FOLDER, exist_ok=True)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)
            imagem = filename
    if not all([titulo, desenvolvedor, ano, genero, sinopse, idioma, plataforma, classificacao, avaliacao]):
        return jsonify({'error': 'Campos obrigatórios faltando'}), 400
    if controller.editar_jogo(id, titulo, desenvolvedor, ano, genero, sinopse, idioma, plataforma, classificacao, avaliacao, imagem, destaque):
        return jsonify({'message': 'Jogo atualizado'})
    return jsonify({'error': 'Erro ao atualizar'}), 400

@jogo_bp.route('/api/jogos/<int:id>', methods=['DELETE'])
def api_excluir_jogo(id):
    if controller.remover_jogo(id):
        return jsonify({'message': 'Jogo excluído'})
    return jsonify({'error': 'Erro ao excluir'}), 400
