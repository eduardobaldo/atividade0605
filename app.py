from repository.unidade_repository import UnidadeRepository
from repository.filme_repository import FilmeRepository
from repository.sessao_repository import SessaoRepository
from repository.venda_repository import VendaRepository
from service.unidade_service import UnidadeService
from service.filme_service import FilmeService
from service.sessao_service import SessaoService
from service.venda_service import VendaService
from controller.unidade_controller import UnidadeController
from controller.filme_controller import FilmeController
from controller.sessao_controller import SessaoController
from controller.venda_controller import VendaController
from view.cinema_view_web import CinemaViewWeb


def main():
    unidade_repo = UnidadeRepository()
    filme_repo = FilmeRepository()
    sessao_repo = SessaoRepository()
    venda_repo = VendaRepository()

    unidade_service = UnidadeService(unidade_repo)
    filme_service = FilmeService(filme_repo)
    sessao_service = SessaoService(sessao_repo, unidade_repo, filme_repo)
    venda_service = VendaService(venda_repo, sessao_repo)

    unidade_ctrl = UnidadeController(unidade_service)
    filme_ctrl = FilmeController(filme_service)
    sessao_ctrl = SessaoController(sessao_service)
    venda_ctrl = VendaController(venda_service)

    view_web = CinemaViewWeb(unidade_ctrl, filme_ctrl, sessao_ctrl, venda_ctrl)
    view_web.run()


if __name__ == "__main__":
    main()
