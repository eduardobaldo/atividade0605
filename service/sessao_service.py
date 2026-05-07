from model.sessao import Sessao


class SessaoService:

    def __init__(self, repository, unidade_repo, filme_repo):
        self.repository = repository
        self.unidade_repo = unidade_repo
        self.filme_repo = filme_repo

    def criar_sessao(self, unidade_id, filme_id, data, horario, sala):
        unidade = self.unidade_repo.buscar_por_id(int(unidade_id))
        if not unidade:
            raise ValueError("Unidade não encontrada!")
        filme = self.filme_repo.buscar_por_id(int(filme_id))
        if not filme:
            raise ValueError("Filme não encontrado!")
        if not data or not horario:
            raise ValueError("Data e horário são obrigatórios!")
        if int(sala) <= 0 or int(sala) > unidade.num_salas:
            raise ValueError(f"Sala inválida! A unidade possui {unidade.num_salas} sala(s).")
        if self.repository.existe_conflito(int(unidade_id), int(filme_id), data, horario, int(sala)):
            raise ValueError("Já existe uma sessão com esse filme, sala e horário nessa unidade!")
        sessao = Sessao(int(unidade_id), int(filme_id), data, horario, int(sala))
        self.repository.salvar(sessao)

    def listar_sessoes(self):
        return self.repository.listar()

    def listar_sessoes_por_unidade(self, unidade_id):
        return self.repository.listar_por_unidade(int(unidade_id))

    def buscar_sessao(self, sessao_id):
        sessao = self.repository.buscar_por_id(int(sessao_id))
        if not sessao:
            raise ValueError("Sessão não encontrada!")
        return sessao
