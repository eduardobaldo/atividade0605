from db.database import get_connection
from model.unidade import Unidade


class UnidadeRepository:

    def salvar(self, unidade):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO unidades (nome, cidade, estado, bairro, num_salas) VALUES (?, ?, ?, ?, ?)",
            (unidade.nome, unidade.cidade, unidade.estado, unidade.bairro, unidade.num_salas)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cidade, estado, bairro, num_salas FROM unidades")
        registros = cursor.fetchall()
        conn.close()
        return [Unidade(r[1], r[2], r[3], r[4], r[5], id=r[0]) for r in registros]

    def buscar_por_id(self, unidade_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nome, cidade, estado, bairro, num_salas FROM unidades WHERE id = ?",
            (unidade_id,)
        )
        r = cursor.fetchone()
        conn.close()
        if r:
            return Unidade(r[1], r[2], r[3], r[4], r[5], id=r[0])
        return None
