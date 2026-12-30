from banco_dados.db_sqlite import db
from modelos.classes import PedidoObter

# -- ADICIONAR PedidoObter --
def adicionar(pedido):
    db.session.add(pedido)
    db.session.commit()

# -- BUSCAR PEDIDO POR PRODUTO (retorna o pedido mais antigo / primeiro) --
def buscar_por_produto(id_produto):
    return db.session.query(PedidoObter).filter_by(id_produto=id_produto).first()

# -- BUSCAR POR USUARIO E PRODUTO --
def buscar_por_usuario_e_produto(id_usuario, id_produto):
    return db.session.query(PedidoObter).filter_by(id_usuario=id_usuario, id_produto=id_produto).first()

# -- EXCLUIR pedido --
def excluir(pedido):
    db.session.delete(pedido)
    db.session.commit()

# -- EXIBIR TODOS OS PEDIDOS (útil para admin) --
def exibirTudo():
    return db.session.query(PedidoObter).all()
