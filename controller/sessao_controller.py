class SessaoController:

    def __init__(self, service):
        self.service = service

    def request_criar(self, unidade_id, filme_id, data, horario, sala):
        try:
            self.service.criar_sessao(unidade_id, filme_id, data, horario, sala)
            return {"mensagem": "Sessão criada com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_listar(self):
        try:
            sessoes = self.service.listar_sessoes()
            return [
                {"id": s.id, "unidade_id": s.unidade_id, "filme_id": s.filme_id,
                 "data": s.data, "horario": s.horario, "sala": s.sala}
                for s in sessoes
            ]
        except Exception as e:
            return {"erro": str(e)}

    def request_listar_por_unidade(self, unidade_id):
        try:
            sessoes = self.service.listar_sessoes_por_unidade(unidade_id)
            return [
                {"id": s.id, "unidade_id": s.unidade_id, "filme_id": s.filme_id,
                 "data": s.data, "horario": s.horario, "sala": s.sala}
                for s in sessoes
            ]
        except Exception as e:
            return {"erro": str(e)}
