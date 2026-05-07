from db.database import get_connection
from model.sessao import Sessao


class SessaoRepository:

    def salvar(self, sessao):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO sessoes (unidade_id, filme_id, data, horario, sala) VALUES (?, ?, ?, ?, ?)",
            (sessao.unidade_id, sessao.filme_id, sessao.data, sessao.horario, sessao.sala)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, unidade_id, filme_id, data, horario, sala FROM sessoes")
        registros = cursor.fetchall()
        conn.close()
        return [Sessao(r[1], r[2], r[3], r[4], r[5], id=r[0]) for r in registros]

    def listar_por_unidade(self, unidade_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, unidade_id, filme_id, data, horario, sala FROM sessoes WHERE unidade_id = ?",
            (unidade_id,)
        )
        registros = cursor.fetchall()
        conn.close()
        return [Sessao(r[1], r[2], r[3], r[4], r[5], id=r[0]) for r in registros]

    def buscar_por_id(self, sessao_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, unidade_id, filme_id, data, horario, sala FROM sessoes WHERE id = ?",
            (sessao_id,)
        )
        r = cursor.fetchone()
        conn.close()
        if r:
            return Sessao(r[1], r[2], r[3], r[4], r[5], id=r[0])
        return None

    def existe_conflito(self, unidade_id, filme_id, data, horario, sala):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT COUNT(*) FROM sessoes WHERE unidade_id=? AND filme_id=? AND data=? AND horario=? AND sala=?",
            (unidade_id, filme_id, data, horario, sala)
        )
        count = cursor.fetchone()[0]
        conn.close()
        return count > 0
