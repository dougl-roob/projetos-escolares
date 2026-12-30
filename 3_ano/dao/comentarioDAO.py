from app import get_db_connection

class ComentarioDAO:
    def adicionar_comentario(self, id_jogo, email_usuario, texto, avaliacao):
        connection = get_db_connection()
        if connection is None:
            return False
        try:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO comentarios (id_jogo, email, texto, avaliacao) VALUES (%s, %s, %s, %s)",
                (id_jogo, email_usuario, texto, avaliacao)
            )
            connection.commit()
            cursor.close()
            return True
        except Exception as e:
            print(f"Erro ao adicionar comentário: {e}")
            return False
        finally:
            connection.close()

    def excluir_comentario(self, id_comentario, email_usuario):
        connection = get_db_connection()
        if connection is None:
            return False
        try:
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM comentarios WHERE id = %s AND email = %s",
                (id_comentario, email_usuario)
            )
            connection.commit()
            cursor.close()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Erro ao excluir comentário: {e}")
            return False
        finally:
            connection.close()

    def listar_comentarios(self, id_jogo):
        connection = get_db_connection()
        if connection is None:
            return []
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                "SELECT c.id, c.texto, c.avaliacao, c.data_cadastro, u.nome FROM comentarios c JOIN usuarios u ON c.email = u.email WHERE c.id_jogo = %s ORDER BY c.data_cadastro DESC",
                (id_jogo,)
            )
            comentarios = cursor.fetchall()
            cursor.close()
            return comentarios
        except Exception as e:
            print(f"Erro ao listar comentários: {e}")
            return []
        finally:
            connection.close()

    def media_avaliacao(self, id_jogo):
        connection = get_db_connection()
        if connection is None:
            return 0
        try:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT AVG(avaliacao) FROM comentarios WHERE id_jogo = %s",
                (id_jogo,)
            )
            media = cursor.fetchone()[0]
            cursor.close()
            return media if media is not None else 0
        except Exception as e:
            print(f"Erro ao calcular média de avaliação: {e}")
            return 0
        finally:
            connection.close()
