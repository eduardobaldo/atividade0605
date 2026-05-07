from db.database import get_connection
from model.filme import Filme


class FilmeRepository:

    def salvar(self, filme):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO filmes (titulo, duracao, classificacao, genero, sinopse) VALUES (?, ?, ?, ?, ?)",
            (filme.titulo, filme.duracao, filme.classificacao, filme.genero, filme.sinopse)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, titulo, duracao, classificacao, genero, sinopse FROM filmes")
        registros = cursor.fetchall()
        conn.close()
        return [Filme(r[1], r[2], r[3], r[4], r[5], id=r[0]) for r in registros]

    def listar_por_genero(self, genero):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, titulo, duracao, classificacao, genero, sinopse FROM filmes WHERE LOWER(genero) = LOWER(?)",
            (genero,)
        )
        registros = cursor.fetchall()
        conn.close()
        return [Filme(r[1], r[2], r[3], r[4], r[5], id=r[0]) for r in registros]

    def buscar_por_id(self, filme_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, titulo, duracao, classificacao, genero, sinopse FROM filmes WHERE id = ?",
            (filme_id,)
        )
        r = cursor.fetchone()
        conn.close()
        if r:
            return Filme(r[1], r[2], r[3], r[4], r[5], id=r[0])
        return None
