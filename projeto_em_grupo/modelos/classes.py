from banco_dados.db_sqlite import db
from sqlalchemy import Enum
from datetime import datetime

# Relacionamento 1:N
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50))
    email = db.Column(db.String(50))
    senha = db.Column(db.String(10))
    confSenha = db.Column(db.String(10))
    bloqueado = db.Column(db.Boolean, default=False)

    produto =  db.relationship('Produto', backref='usuario')
    interesse = db.relationship('MeusInteresses', backref='usuario')

# Relacionamento 1:N
class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50))
    descricao = db.Column(db.String(100))
    tamanho = db.Column(db.String(10))
    categorias = db.Column(Enum('Roupa', 'Calçado' , 'Material Escolar'))
    cor = db.Column(db.String(20))
    marca = db.Column(db.String(20))
    imagem = db.Column(db.String(200))

    status = db.Column(db.String(30), default='Disponível')
    aprovado = db.Column(db.Boolean, default=False)  # Novo campo para aprovação
    notificado = db.Column(db.Boolean, default=False)  # Novo campo para notificação

    id_doador = db.Column(db.Integer, db.ForeignKey('usuario.id'))

    interesse = db.relationship('MeusInteresses', backref='produto')

# Relacionamento 1:N
class MeusInteresses(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    id_produto = db.Column(db.Integer, db.ForeignKey('produto.id'))


class PedidoObter(db.Model):
    __tablename__ = 'pedido_obter'
    id = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    id_produto = db.Column(db.Integer, db.ForeignKey('produto.id'))
    data_pedido = db.Column(db.DateTime, default=datetime.utcnow)

class ProdutosObtidos(db.Model):
    __tablename__ = 'produtos_obtidos'
    id = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    id_produto = db.Column(db.Integer, db.ForeignKey('produto.id'))
    data_obtencao = db.Column(db.DateTime, default=datetime.utcnow)
    notificado = db.Column(db.Boolean, default=False)