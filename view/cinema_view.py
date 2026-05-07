class CinemaView:

    def __init__(self, unidade_ctrl, filme_ctrl, sessao_ctrl, venda_ctrl):
        self.unidade_ctrl = unidade_ctrl
        self.filme_ctrl = filme_ctrl
        self.sessao_ctrl = sessao_ctrl
        self.venda_ctrl = venda_ctrl

    def iniciar(self):
        while True:
            self._mostrar_menu()
            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.solicita_cadastro_unidade()
            elif opcao == "2":
                self.solicita_listagem_unidades()
            elif opcao == "3":
                self.solicita_cadastro_filme()
            elif opcao == "4":
                self.solicita_listagem_filmes()
            elif opcao == "5":
                self.solicita_filmes_por_genero()
            elif opcao == "6":
                self.solicita_criacao_sessao()
            elif opcao == "7":
                self.solicita_listagem_sessoes()
            elif opcao == "8":
                self.solicita_registro_venda()
            elif opcao == "9":
                self.solicita_consulta_ingressos()
            elif opcao == "0":
                print("\nSaindo do sistema. Até logo!")
                break
            else:
                print("\nOpção inválida! Tente novamente.")

    # --- Unidade ---

    def solicita_cadastro_unidade(self):
        print("\n--- CADASTRAR UNIDADE ---")
        nome = self._ler_campo("Nome da unidade: ")
        cidade = self._ler_campo("Cidade: ")
        estado = self._ler_campo("Estado (sigla): ")
        bairro = self._ler_campo("Bairro: ")
        num_salas = self._ler_campo("Número de salas: ")
        resposta = self.unidade_ctrl.request_cadastrar(nome, cidade, estado, bairro, num_salas)
        self._exibe_resposta(resposta)

    def solicita_listagem_unidades(self):
        resposta = self.unidade_ctrl.request_listar()
        print("\n--- UNIDADES CADASTRADAS ---")
        if isinstance(resposta, dict) and "erro" in resposta:
            print("Erro:", resposta["erro"])
        elif not resposta:
            print("Nenhuma unidade cadastrada.")
        else:
            for u in resposta:
                print(f"  [{u['id']}] {u['nome']} - {u['bairro']}, {u['cidade']}/{u['estado']} | Salas: {u['num_salas']}")

    # --- Filme ---

    def solicita_cadastro_filme(self):
        print("\n--- CADASTRAR FILME ---")
        titulo = self._ler_campo("Título: ")
        duracao = self._ler_campo("Duração (em minutos): ")
        print("  Classificações válidas: Livre, 10, 12, 14, 16, 18")
        classificacao = self._ler_campo("Classificação etária: ")
        genero = self._ler_campo("Gênero: ")
        sinopse = input("Sinopse (opcional): ").strip()
        resposta = self.filme_ctrl.request_cadastrar(titulo, duracao, classificacao, genero, sinopse)
        self._exibe_resposta(resposta)

    def solicita_listagem_filmes(self):
        resposta = self.filme_ctrl.request_listar()
        print("\n--- FILMES CADASTRADOS ---")
        if isinstance(resposta, dict) and "erro" in resposta:
            print("Erro:", resposta["erro"])
        elif not resposta:
            print("Nenhum filme cadastrado.")
        else:
            for f in resposta:
                print(f"  [{f['id']}] {f['titulo']} ({f['genero']}) | {f['duracao']} min | {f['classificacao']} anos")

    def solicita_filmes_por_genero(self):
        print("\n--- FILMES POR GÊNERO ---")
        genero = self._ler_campo("Informe o gênero: ")
        resposta = self.filme_ctrl.request_listar_por_genero(genero)
        if isinstance(resposta, dict) and "erro" in resposta:
            print("Erro:", resposta["erro"])
        elif not resposta:
            print(f"Nenhum filme encontrado para o gênero '{genero}'.")
        else:
            for f in resposta:
                print(f"  [{f['id']}] {f['titulo']} | {f['duracao']} min | {f['classificacao']} anos")

    # --- Sessão ---

    def solicita_criacao_sessao(self):
        print("\n--- CRIAR SESSÃO ---")
        self.solicita_listagem_unidades()
        self.solicita_listagem_filmes()
        unidade_id = self._ler_campo("ID da unidade: ")
        filme_id = self._ler_campo("ID do filme: ")
        data = self._ler_campo("Data (dd/mm/aaaa): ")
        horario = self._ler_campo("Horário (hh:mm): ")
        sala = self._ler_campo("Número da sala: ")
        resposta = self.sessao_ctrl.request_criar(unidade_id, filme_id, data, horario, sala)
        self._exibe_resposta(resposta)

    def solicita_listagem_sessoes(self):
        resposta = self.sessao_ctrl.request_listar()
        print("\n--- SESSÕES CADASTRADAS ---")
        if isinstance(resposta, dict) and "erro" in resposta:
            print("Erro:", resposta["erro"])
        elif not resposta:
            print("Nenhuma sessão cadastrada.")
        else:
            for s in resposta:
                print(f"  [{s['id']}] Unidade: {s['unidade_id']} | Filme: {s['filme_id']} | "
                      f"Sala {s['sala']} | {s['data']} às {s['horario']}")

    # --- Venda de Ingressos ---

    def solicita_registro_venda(self):
        print("\n--- REGISTRAR VENDA DE INGRESSOS ---")
        self.solicita_listagem_sessoes()
        sessao_id = self._ler_campo("ID da sessão: ")
        quantidade = self._ler_campo("Quantidade de ingressos vendidos: ")
        resposta = self.venda_ctrl.request_registrar(sessao_id, quantidade)
        self._exibe_resposta(resposta)

    def solicita_consulta_ingressos(self):
        print("\n--- CONSULTAR INGRESSOS VENDIDOS ---")
        print("[1] Por sessão")
        print("[2] Por unidade")
        print("[3] Por filme")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            sessao_id = self._ler_campo("ID da sessão: ")
            resposta = self.venda_ctrl.request_total_por_sessao(sessao_id)
            if "erro" in resposta:
                print("Erro:", resposta["erro"])
            else:
                print(f"\nTotal de ingressos na sessão {resposta['sessao_id']}: {resposta['total']}")

        elif opcao == "2":
            self.solicita_listagem_unidades()
            unidade_id = self._ler_campo("ID da unidade: ")
            resposta = self.venda_ctrl.request_total_por_unidade(unidade_id)
            if "erro" in resposta:
                print("Erro:", resposta["erro"])
            else:
                print(f"\nTotal de ingressos na unidade {resposta['unidade_id']}: {resposta['total']}")

        elif opcao == "3":
            self.solicita_listagem_filmes()
            filme_id = self._ler_campo("ID do filme: ")
            resposta = self.venda_ctrl.request_total_por_filme(filme_id)
            if "erro" in resposta:
                print("Erro:", resposta["erro"])
            else:
                print(f"\nTotal de ingressos do filme {resposta['filme_id']}: {resposta['total']}")
        else:
            print("Opção inválida!")

    # --- Utilitários ---

    def _exibe_resposta(self, resposta):
        if "erro" in resposta:
            print("Erro:", resposta["erro"])
        else:
            print(">>", resposta.get("mensagem", resposta))

    def _ler_campo(self, label):
        while True:
            valor = input(label).strip()
            if valor:
                return valor
            print("   Campo obrigatório! Tente novamente.")

    def _mostrar_menu(self):
        print("\n" + "=" * 48)
        print("       SISTEMA DE REDE DE CINEMAS")
        print("=" * 48)
        print("  [1] Cadastrar Unidade")
        print("  [2] Listar Unidades")
        print("  [3] Cadastrar Filme")
        print("  [4] Listar Filmes")
        print("  [5] Consultar Filmes por Gênero")
        print("  [6] Criar Sessão")
        print("  [7] Listar Sessões")
        print("  [8] Registrar Venda de Ingressos")
        print("  [9] Consultar Ingressos Vendidos")
        print("  [0] Sair")
        print("=" * 48)
