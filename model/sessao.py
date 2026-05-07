class Sessao:
    def __init__(self, unidade_id, filme_id, data, horario, sala, id=None):
        self.id = id
        self.unidade_id = unidade_id
        self.filme_id = filme_id
        self.data = data
        self.horario = horario
        self.sala = sala

    def __str__(self):
        return (f"[{self.id}] Unidade ID: {self.unidade_id} | Filme ID: {self.filme_id} | "
                f"Sala {self.sala} | {self.data} às {self.horario}")
