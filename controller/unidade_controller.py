class UnidadeController:

    def __init__(self, service):
        self.service = service

    def request_cadastrar(self, nome, cidade, estado, bairro, num_salas):
        try:
            self.service.cadastrar_unidade(nome, cidade, estado, bairro, num_salas)
            return {"mensagem": "Unidade cadastrada com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_listar(self):
        try:
            unidades = self.service.listar_unidades()
            return [
                {"id": u.id, "nome": u.nome, "cidade": u.cidade,
                 "estado": u.estado, "bairro": u.bairro, "num_salas": u.num_salas}
                for u in unidades
            ]
        except Exception as e:
            return {"erro": str(e)}
