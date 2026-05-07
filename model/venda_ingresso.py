class VendaIngresso:
    def __init__(self, sessao_id, quantidade, id=None):
        self.id = id
        self.sessao_id = sessao_id
        self.quantidade = quantidade

    def __str__(self):
        return f"[{self.id}] Sessão ID: {self.sessao_id} | Ingressos vendidos: {self.quantidade}"
