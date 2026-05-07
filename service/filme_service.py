from model.filme import Filme


class FilmeService:

    def __init__(self, repository):
        self.repository = repository

    def cadastrar_filme(self, titulo, duracao, classificacao, genero, sinopse):
        if not titulo or not genero:
            raise ValueError("Título e gênero são obrigatórios!")
        if int(duracao) <= 0:
            raise ValueError("A duração do filme deve ser maior que zero!")
        if classificacao not in Filme.CLASSIFICACOES_VALIDAS:
            raise ValueError(f"Classificação inválida! Use: {', '.join(Filme.CLASSIFICACOES_VALIDAS)}")
        filme = Filme(titulo, int(duracao), classificacao, genero, sinopse)
        self.repository.salvar(filme)

    def listar_filmes(self):
        return self.repository.listar()

    def listar_por_genero(self, genero):
        return self.repository.listar_por_genero(genero)

    def buscar_filme(self, filme_id):
        filme = self.repository.buscar_por_id(filme_id)
        if not filme:
            raise ValueError("Filme não encontrado!")
        return filme
