from db.database import get_connection
from model.venda_ingresso import VendaIngresso


class VendaRepository:

    def salvar(self, venda):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO vendas_ingresso (sessao_id, quantidade) VALUES (?, ?)",
            (venda.sessao_id, venda.quantidade)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, sessao_id, quantidade FROM vendas_ingresso")
        registros = cursor.fetchall()
        conn.close()
        return [VendaIngresso(r[1], r[2], id=r[0]) for r in registros]

    def total_por_sessao(self, sessao_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT SUM(quantidade) FROM vendas_ingresso WHERE sessao_id = ?",
            (sessao_id,)
        )
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0

    def total_por_unidade(self, unidade_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(vi.quantidade)
            FROM vendas_ingresso vi
            JOIN sessoes s ON vi.sessao_id = s.id
            WHERE s.unidade_id = ?
        """, (unidade_id,))
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0

    def total_por_filme(self, filme_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(vi.quantidade)
            FROM vendas_ingresso vi
            JOIN sessoes s ON vi.sessao_id = s.id
            WHERE s.filme_id = ?
        """, (filme_id,))
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0
