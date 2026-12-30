class Jogo:
    def __init__(self, titulo, desenvolvedor, ano, genero, sinopse,
                 idioma, plataforma, classificacao, avaliacao, imagem=None, id=-1):
        self.__id = id

        self.__titulo = titulo.title()
        self.__desenvolvedor = desenvolvedor
        self.__ano = int(ano) if ano else 0
        self.__genero = genero
        self.__sinopse = sinopse
        self.__idioma = idioma
        self.__plataforma = plataforma
        self.__classificacao = classificacao
        self.__avaliacao = float(avaliacao)
        self.__imagem = imagem
        self.__destaque = False

    def marcar_como_destaque(self):
        self.__destaque = True
        
    def remover_destaque(self):
        self.__destaque = False
        
    @property
    def id(self):
        return self.__id
        
    @property
    def titulo(self):
        return self.__titulo
        
    @property
    def desenvolvedor(self):
        return self.__desenvolvedor
        
    @property
    def ano(self):
        return self.__ano
        
    @property
    def genero(self):
        return self.__genero
        
    @property
    def sinopse(self):
        return self.__sinopse
        
    @property
    def idioma(self):
        return self.__idioma
        
    @property
    def plataforma(self):
        return self.__plataforma
        
    @property
    def classificacao(self):
        return self.__classificacao
        
    @property
    def avaliacao(self):
        return self.__avaliacao

    @property
    def imagem(self):
        return self.__imagem
        
    @property
    def destaque(self):
        return self.__destaque

    # Setters
    @titulo.setter
    def titulo(self, titulo):
        self.__titulo = titulo.title()
        
    @desenvolvedor.setter
    def desenvolvedor(self, desenvolvedor):
        self.__desenvolvedor = desenvolvedor
        
    @ano.setter
    def ano(self, ano):
        self.__ano = int(ano) if ano else 0
        
    @genero.setter
    def genero(self, genero):
        self.__genero = genero
        
    @sinopse.setter
    def sinopse(self, sinopse):
        self.__sinopse = sinopse
        
    @idioma.setter
    def idioma(self, idioma):
        self.__idioma = idioma
        
    @plataforma.setter
    def plataforma(self, plataforma):
        self.__plataforma = plataforma
        
    @classificacao.setter
    def classificacao(self, classificacao):
        self.__classificacao = classificacao
        
    @avaliacao.setter
    def avaliacao(self, avaliacao):
        self.__avaliacao = float(avaliacao)

    @imagem.setter
    def imagem(self, imagem):
        self.__imagem = imagem

    def to_dict(self):
        return {
            'id': self.__id,
            'titulo': self.__titulo,
            'desenvolvedor': self.__desenvolvedor,
            'ano': self.__ano,
            'genero': self.__genero,
            'sinopse': self.__sinopse,
            'idioma': self.__idioma,
            'plataforma': self.__plataforma,
            'classificacao': self.__classificacao,
            'avaliacao': self.__avaliacao,
            'imagem': self.__imagem,
            'destaque': self.__destaque
        }
