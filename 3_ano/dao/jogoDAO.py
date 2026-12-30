import sqlite3
import os

from model.jogo import Jogo

class JogoDAO:
    def __init__(self):
        db_path = os.path.join(os.path.dirname(__file__), '..', 'judo.db')
        self.__conexao = sqlite3.connect(db_path, check_same_thread=False)
        self.__cursor = self.__conexao.cursor()
        self.__cursor.execute('''
            CREATE TABLE IF NOT EXISTS jogos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                desenvolvedor TEXT NOT NULL,
                ano INTEGER NOT NULL,
                genero TEXT NOT NULL,
                sinopse TEXT NOT NULL,
                idioma TEXT NOT NULL,
                plataforma TEXT NOT NULL,
                classificacao TEXT NOT NULL,
                avaliacao REAL NOT NULL,
                imagem TEXT,
                destaque BOOLEAN DEFAULT 0
            )
        ''')
        self.__conexao.commit()

    def inserir_jogo(self, jogo):
        try:
            sql = """INSERT INTO jogos
                    (titulo, desenvolvedor, ano, genero, sinopse, idioma,
                     plataforma, classificacao, avaliacao, imagem, destaque)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""
            valores = (jogo.titulo, jogo.desenvolvedor, jogo.ano, jogo.genero,
                      jogo.sinopse, jogo.idioma, jogo.plataforma,
                      jogo.classificacao, jogo.avaliacao, jogo.imagem, jogo.destaque)
            self.__cursor.execute(sql, valores)
            self.__conexao.commit()
            return self.__cursor.lastrowid
        except Exception as e:
            print(f"Erro ao inserir jogo: {e}")
            self.__conexao.rollback()
            return None

    def listar_jogos(self):
        try:
            sql = """SELECT id, titulo, desenvolvedor, ano, genero, sinopse,
                    idioma, plataforma, classificacao, avaliacao, imagem, destaque
                    FROM jogos ORDER BY titulo"""
            self.__cursor.execute(sql)
            resultados = self.__cursor.fetchall()
            lista = []
            for r in resultados:
                id, titulo, desenvolvedor, ano, genero, sinopse, idioma, \
                plataforma, classificacao, avaliacao, imagem, destaque = r
                novo_jogo = Jogo(titulo, desenvolvedor, ano, genero, sinopse,
                               idioma, plataforma, classificacao, avaliacao, imagem, id)
                if destaque:
                    novo_jogo.marcar_como_destaque()
                lista.append(novo_jogo)
            return lista
        except Exception as e:
            print(f"Erro ao listar jogos: {e}")
            return []

    def listar_destaques(self):
        try:
            sql = """SELECT id, titulo, desenvolvedor, ano, genero, sinopse,
                    idioma, plataforma, classificacao, avaliacao, imagem, destaque
                    FROM jogos WHERE destaque = 1 ORDER BY avaliacao DESC"""
            self.__cursor.execute(sql)
            resultados = self.__cursor.fetchall()
            lista = []
            for r in resultados:
                id, titulo, desenvolvedor, ano, genero, sinopse, idioma, \
                plataforma, classificacao, avaliacao, imagem, destaque = r
                novo_jogo = Jogo(titulo, desenvolvedor, ano, genero, sinopse,
                               idioma, plataforma, classificacao, avaliacao, imagem, id)
                novo_jogo.marcar_como_destaque()
                lista.append(novo_jogo)
            return lista
        except Exception as e:
            print(f"Erro ao listar destaques: {e}")
            return []

    def buscar_jogo(self, id):
        sql = """SELECT id, titulo, desenvolvedor, ano, genero, sinopse, 
                idioma, plataforma, classificacao, avaliacao, imagem, destaque 
                FROM jogos WHERE id = ?"""
        valores = (id,)
        self.__cursor.execute(sql, valores)
        resultado = self.__cursor.fetchone()
        
        if resultado:
            id, titulo, desenvolvedor, ano, genero, sinopse, idioma, \
            plataforma, classificacao, avaliacao, imagem, destaque = resultado
            novo_jogo = Jogo(titulo, desenvolvedor, ano, genero, sinopse,
                           idioma, plataforma, classificacao, avaliacao, imagem, id)
            if destaque:
                novo_jogo.marcar_como_destaque()
            return novo_jogo
        return None

    def excluir(self, id):
        try:
            sql = "DELETE FROM jogos WHERE id = ?"
            valores = (id,)
            self.__cursor.execute(sql, valores)
            self.__conexao.commit()
            return self.__cursor.rowcount > 0
        except Exception as e:
            print(f"Erro ao excluir jogo: {e}")
            self.__conexao.rollback()
            return False

    def editar(self, jogo):
        try:
            if jogo.imagem:
                sql = "UPDATE jogos SET titulo = ?, desenvolvedor = ?, ano = ?, genero = ?, sinopse = ?, idioma = ?, plataforma = ?, classificacao = ?, avaliacao = ?, imagem = ?, destaque = ? WHERE id = ?"
                valores = (jogo.titulo, jogo.desenvolvedor, jogo.ano, jogo.genero,
                          jogo.sinopse, jogo.idioma, jogo.plataforma,
                          jogo.classificacao, jogo.avaliacao, jogo.imagem, jogo.destaque, jogo.id)
            else:
                sql = "UPDATE jogos SET titulo = ?, desenvolvedor = ?, ano = ?, genero = ?, sinopse = ?, idioma = ?, plataforma = ?, classificacao = ?, avaliacao = ?, destaque = ? WHERE id = ?"
                valores = (jogo.titulo, jogo.desenvolvedor, jogo.ano, jogo.genero,
                          jogo.sinopse, jogo.idioma, jogo.plataforma,
                          jogo.classificacao, jogo.avaliacao, jogo.destaque, jogo.id)
            self.__cursor.execute(sql, valores)
            self.__conexao.commit()
            return True
        except Exception as e:
            print(f"Erro ao editar jogo: {e}")
            self.__conexao.rollback()
            return False

    def marcar_destaque(self, id):
        sql = "UPDATE jogos SET destaque = 1 WHERE id = ?"
        valores = (id,)
        self.__cursor.execute(sql, valores)
        self.__conexao.commit()
        return self.__cursor.rowcount > 0

    def remover_destaque(self, id):
        sql = "UPDATE jogos SET destaque = 0 WHERE id = ?"
        valores = (id,)
        self.__cursor.execute(sql, valores)
        self.__conexao.commit()
        return self.__cursor.rowcount > 0

    def buscar_jogos_por_titulo(self, titulo):
        sql = """SELECT id, titulo, desenvolvedor, ano, genero, sinopse, 
                idioma, plataforma, classificacao, avaliacao, imagem, destaque 
                FROM jogos WHERE titulo LIKE ? ORDER BY titulo"""
        valores = ('%' + titulo + '%',)
        self.__cursor.execute(sql, valores)
        resultados = self.__cursor.fetchall()
        lista = []
        for r in resultados:
            id, titulo, desenvolvedor, ano, genero, sinopse, idioma, \
            plataforma, classificacao, avaliacao, imagem, destaque = r
            novo_jogo = Jogo(titulo, desenvolvedor, ano, genero, sinopse,
                           idioma, plataforma, classificacao, avaliacao, imagem, id)
            if destaque:
                novo_jogo.marcar_como_destaque()
            lista.append(novo_jogo)
        return lista

    def buscar_jogos_por_filtros(self, filtro):
        filtro_like = '%' + filtro + '%'
        sql = """SELECT id, titulo, desenvolvedor, ano, genero, sinopse, 
                idioma, plataforma, classificacao, avaliacao, imagem, destaque 
                FROM jogos WHERE titulo LIKE ? OR desenvolvedor LIKE ? OR 
                ano LIKE ? OR genero LIKE ? OR avaliacao LIKE ? ORDER BY titulo"""
        valores = (filtro_like, filtro_like, filtro_like, filtro_like, filtro_like)
        self.__cursor.execute(sql, valores)
        resultados = self.__cursor.fetchall()
        lista = []
        for r in resultados:
            id, titulo, desenvolvedor, ano, genero, sinopse, idioma, \
            plataforma, classificacao, avaliacao, imagem, destaque = r
            novo_jogo = Jogo(titulo, desenvolvedor, ano, genero, sinopse,
                           idioma, plataforma, classificacao, avaliacao, imagem, id)
            if destaque:
                novo_jogo.marcar_como_destaque()
            lista.append(novo_jogo)
        return lista
