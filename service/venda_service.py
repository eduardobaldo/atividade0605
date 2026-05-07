from model.venda_ingresso import VendaIngresso


class VendaService:

    def __init__(self, repository, sessao_repo):
        self.repository = repository
        self.sessao_repo = sessao_repo

    def registrar_venda(self, sessao_id, quantidade):
        sessao = self.sessao_repo.buscar_por_id(int(sessao_id))
        if not sessao:
            raise ValueError("Sessão não encontrada!")
        if int(quantidade) <= 0:
            raise ValueError("A quantidade de ingressos deve ser maior que zero!")
        venda = VendaIngresso(int(sessao_id), int(quantidade))
        self.repository.salvar(venda)

    def total_por_sessao(self, sessao_id):
        return self.repository.total_por_sessao(int(sessao_id))

    def total_por_unidade(self, unidade_id):
        return self.repository.total_por_unidade(int(unidade_id))

    def total_por_filme(self, filme_id):
        return self.repository.total_por_filme(int(filme_id))
