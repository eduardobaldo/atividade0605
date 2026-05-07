from flask import Flask, jsonify, request


class CinemaViewWeb:

    def __init__(self, unidade_ctrl, filme_ctrl, sessao_ctrl, venda_ctrl):
        self.app = Flask(__name__)
        self.unidade_ctrl = unidade_ctrl
        self.filme_ctrl = filme_ctrl
        self.sessao_ctrl = sessao_ctrl
        self.venda_ctrl = venda_ctrl
        self._configurar_rotas()

    def _configurar_rotas(self):

        @self.app.route("/unidades", methods=["GET"])
        def listar_unidades():
            return jsonify(self.unidade_ctrl.request_listar())

        @self.app.route("/unidades", methods=["POST"])
        def cadastrar_unidade():
            dados = request.get_json()
            resposta = self.unidade_ctrl.request_cadastrar(
                dados.get("nome"), dados.get("cidade"), dados.get("estado"),
                dados.get("bairro"), dados.get("num_salas")
            )
            return jsonify(resposta)

        @self.app.route("/filmes", methods=["GET"])
        def listar_filmes():
            genero = request.args.get("genero")
            if genero:
                return jsonify(self.filme_ctrl.request_listar_por_genero(genero))
            return jsonify(self.filme_ctrl.request_listar())

        @self.app.route("/filmes", methods=["POST"])
        def cadastrar_filme():
            dados = request.get_json()
            resposta = self.filme_ctrl.request_cadastrar(
                dados.get("titulo"), dados.get("duracao"), dados.get("classificacao"),
                dados.get("genero"), dados.get("sinopse")
            )
            return jsonify(resposta)

        @self.app.route("/sessoes", methods=["GET"])
        def listar_sessoes():
            unidade_id = request.args.get("unidade_id")
            if unidade_id:
                return jsonify(self.sessao_ctrl.request_listar_por_unidade(unidade_id))
            return jsonify(self.sessao_ctrl.request_listar())

        @self.app.route("/sessoes", methods=["POST"])
        def criar_sessao():
            dados = request.get_json()
            resposta = self.sessao_ctrl.request_criar(
                dados.get("unidade_id"), dados.get("filme_id"),
                dados.get("data"), dados.get("horario"), dados.get("sala")
            )
            return jsonify(resposta)

        @self.app.route("/sessoes/<int:sessao_id>/ingressos", methods=["POST"])
        def registrar_venda(sessao_id):
            dados = request.get_json()
            resposta = self.venda_ctrl.request_registrar(sessao_id, dados.get("quantidade"))
            return jsonify(resposta)

        @self.app.route("/sessoes/<int:sessao_id>/ingressos", methods=["GET"])
        def total_por_sessao(sessao_id):
            return jsonify(self.venda_ctrl.request_total_por_sessao(sessao_id))

        @self.app.route("/unidades/<int:unidade_id>/ingressos", methods=["GET"])
        def total_por_unidade(unidade_id):
            return jsonify(self.venda_ctrl.request_total_por_unidade(unidade_id))

        @self.app.route("/filmes/<int:filme_id>/ingressos", methods=["GET"])
        def total_por_filme(filme_id):
            return jsonify(self.venda_ctrl.request_total_por_filme(filme_id))

    def run(self):
        self.app.run(debug=True)
