from banco_dados.db_sqlite import db
from modelos.classes import Produto

# -- ADICIONAR UM Produto --
def adicionar(produto):
    db.session.add(produto)
    db.session.commit()

# -- EXIBIR TODOS OS DADOS DO Produto --
def exibirTudo():
    return db.session.query(Produto).all()

# -- EXIBIR APENAS PRODUTOS DISPONÍVEIS E APROVADOS (para a página inicial) --
def exibir_disponiveis():
    return db.session.query(Produto).filter_by(status='Disponível', aprovado=True).all()

# -- Buscar produtos por status --
def buscar_por_status(status):
    return db.session.query(Produto).filter_by(status=status).all()

#-- BUSCAR Produto PELO ID ---
def buscarID(id):
    return db.session.query(Produto).filter_by(id=id).first()

# -- ALTERAR STATUS DO PRODUTO --
def alterar_status(produto, novo_status):
    produto.status = novo_status
    db.session.commit()

# -- EDITAR Produto --
def editar():
    db.session.commit()

# -- EXCLUIR Produto --
def excluir(produto):
    db.session.delete(produto)
    db.session.commit()

# -- APROVAR Produto --
def aprovar_produto(produto):
    produto.aprovado = True
    produto.notificado = False  # Notificado ainda não enviado
    db.session.commit()

# -- REJEITAR Produto --
def rejeitar_produto(produto):
    # Remover o produto rejeitado do banco de dados
    db.session.delete(produto)
    db.session.commit()

# -- BUSCAR PRODUTOS PENDENTES DE APROVAÇÃO --
def buscar_pendentes_aprovacao():
    return db.session.query(Produto).filter_by(aprovado=False).all()