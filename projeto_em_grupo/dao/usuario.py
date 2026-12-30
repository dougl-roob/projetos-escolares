from banco_dados.db_sqlite import db
from modelos.classes import Usuario

# -- ADICIONAR UM Usuário --
def adicionar(usuario):
    db.session.add(usuario)
    db.session.commit()

# -- EXIBIR TODOS OS DADOS DO Usuário --
def exibirTudo():
    return db.session.query(Usuario).all()

#-- BURCAR Usuário PELO ID ---
def buscarID(id):
    return db.session.query(Usuario).filter_by(id=id).first()

#-- BURCAR Usuário pelo email da sessão ---
def buscarEmail(email):
    return db.session.query(Usuario).filter_by(email=email).first()

# -- EDITAR Usuário --
def editar(usuario):
    db.session.commit()

# -- EXCLUIR Usuário --
def excluir(usuario):
    db.session.delete(usuario)
    db.session.commit()

# -- BLOQUEAR Usuário --
def bloquear_usuario(usuario):
    usuario.bloqueado = True
    db.session.commit()

# -- DESBLOQUEAR Usuário --
def desbloquear_usuario(usuario):
    usuario.bloqueado = False
    db.session.commit()
