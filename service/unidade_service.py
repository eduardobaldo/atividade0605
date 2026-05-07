from model.unidade import Unidade


class UnidadeService:

    def __init__(self, repository):
        self.repository = repository

    def cadastrar_unidade(self, nome, cidade, estado, bairro, num_salas):
        if not nome or not cidade or not estado or not bairro:
            raise ValueError("Todos os campos são obrigatórios!")
        if int(num_salas) <= 0:
            raise ValueError("O número de salas deve ser maior que zero!")
        unidade = Unidade(nome, cidade, estado, bairro, int(num_salas))
        self.repository.salvar(unidade)

    def listar_unidades(self):
        return self.repository.listar()

    def buscar_unidade(self, unidade_id):
        unidade = self.repository.buscar_por_id(unidade_id)
        if not unidade:
            raise ValueError("Unidade não encontrada!")
        return unidade
