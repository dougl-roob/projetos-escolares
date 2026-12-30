from dao.comentarioDAO import ComentarioDAO

class ComentarioController:
    def __init__(self):
        self.dao = ComentarioDAO()

    def adicionar_comentario(self, id_jogo, email_usuario, texto, avaliacao):
        return self.dao.adicionar_comentario(id_jogo, email_usuario, texto, avaliacao)

    def listar_comentarios(self, id_jogo):
        return self.dao.listar_comentarios(id_jogo)

    def media_avaliacao(self, id_jogo):
        return self.dao.media_avaliacao(id_jogo)
