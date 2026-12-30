from banco_dados.db_sqlite import db
from modelos.classes import ProdutosObtidos

# -- ADICIONAR registro de produto obtido --
def adicionar(registro):
    db.session.add(registro)
    db.session.commit()

# -- EXIBIR POR USUÁRIO --
def exibirPorUsuario(usuario):
    return db.session.query(ProdutosObtidos).filter_by(id_usuario=usuario.id).all()

# -- BUSCAR POR PRODUTO --
def buscar_por_produto(id_produto):
    return db.session.query(ProdutosObtidos).filter_by(id_produto=id_produto).first()

# -- MARCAR COMO NOTIFICADO --
def marcar_notificado(registro):
    registro.notificado = True
    db.session.commit()

# -- EXIBIR TODOS (opcional) --
def exibirTudo():
    return db.session.query(ProdutosObtidos).all()
