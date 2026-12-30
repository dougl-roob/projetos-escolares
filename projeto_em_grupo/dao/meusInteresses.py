from banco_dados.db_sqlite import db
from modelos.classes import MeusInteresses

# -- ADICIONAR Meu Interesse --
def adicionar(insteresse):
    db.session.add(insteresse)
    db.session.commit()

# -- EXIBIR TODOS OS DADOS DO Meu Interesse --
def exibirTudo():
    return db.session.query(MeusInteresses).all()

#-- BURCAR Meu Interesse PELO ID ---
def buscarID(id):
    return db.session.query(MeusInteresses).filter_by(id=id).first()

# -- EXIBIR TODOS OS INTERESSES DE UM USUÁRIO --
def exibirPorUsuario(usuario):
    return db.session.query(MeusInteresses).filter_by(id_usuario=usuario.id).all()

#-- BURCAR Usuário e Produto PELO ID ---
def buscarUP(usuario, produto):
    return db.session.query(MeusInteresses).filter_by(id_usuario=usuario.id, id_produto=produto.id).first()

# -- EXCLUIR Meu Interesse -- 
def excluir(interesse):
    db.session.delete(interesse)
    db.session.commit()