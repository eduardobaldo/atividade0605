class Filme:
    CLASSIFICACOES_VALIDAS = ["Livre", "10", "12", "14", "16", "18"]

    def __init__(self, titulo, duracao, classificacao, genero, sinopse, id=None):
        self.id = id
        self.titulo = titulo
        self.duracao = duracao  # em minutos
        self.classificacao = classificacao
        self.genero = genero
        self.sinopse = sinopse

    def __str__(self):
        return f"[{self.id}] {self.titulo} ({self.genero}) | {self.duracao} min | {self.classificacao} anos"
