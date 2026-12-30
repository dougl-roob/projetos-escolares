class Comentario:
    def __init__(self, id_jogo, id_usuario, texto, avaliacao, id=-1):
        self.__id = id
        self.__id_jogo = id_jogo
        self.__id_usuario = id_usuario
        self.__texto = texto
        self.__avaliacao = float(avaliacao)

    @property
    def id(self):
        return self.__id

    @property
    def id_jogo(self):
        return self.__id_jogo

    @property
    def id_usuario(self):
        return self.__id_usuario

    @property
    def texto(self):
        return self.__texto

    @property
    def avaliacao(self):
        return self.__avaliacao

    @texto.setter
    def texto(self, texto):
        self.__texto = texto

    @avaliacao.setter
    def avaliacao(self, avaliacao):
        self.__avaliacao = float(avaliacao)
