class Unidade:
    def __init__(self, nome, cidade, estado, bairro, num_salas, id=None):
        self.id = id
        self.nome = nome
        self.cidade = cidade
        self.estado = estado
        self.bairro = bairro
        self.num_salas = num_salas

    def __str__(self):
        return f"[{self.id}] {self.nome} - {self.bairro}, {self.cidade}/{self.estado} | Salas: {self.num_salas}"
