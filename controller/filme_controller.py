class FilmeController:

    def __init__(self, service):
        self.service = service

    def request_cadastrar(self, titulo, duracao, classificacao, genero, sinopse):
        try:
            self.service.cadastrar_filme(titulo, duracao, classificacao, genero, sinopse)
            return {"mensagem": "Filme cadastrado com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_listar(self):
        try:
            filmes = self.service.listar_filmes()
            return [
                {"id": f.id, "titulo": f.titulo, "duracao": f.duracao,
                 "classificacao": f.classificacao, "genero": f.genero, "sinopse": f.sinopse}
                for f in filmes
            ]
        except Exception as e:
            return {"erro": str(e)}

    def request_listar_por_genero(self, genero):
        try:
            filmes = self.service.listar_por_genero(genero)
            return [
                {"id": f.id, "titulo": f.titulo, "duracao": f.duracao,
                 "classificacao": f.classificacao, "genero": f.genero, "sinopse": f.sinopse}
                for f in filmes
            ]
        except Exception as e:
            return {"erro": str(e)}
