from arquivos_auxiliares.menus.menu_principal import menu_principal
from arquivos_auxiliares.menus.limpar_tela import limpar_tela


class SIGIC:

    def __init__(
        self,
        gerenciador,
        gerenciador_modos,
        gerenciador_energia,
        armazenamento,
        gerenciador_rede
    ):
        self.gerenciador = gerenciador
        self.gerenciador_modos = gerenciador_modos
        self.gerenciador_energia = gerenciador_energia
        self.armazenamento = armazenamento
        self.gerenciador_rede = gerenciador_rede

    def executar(self):

        while True:
            continuar = menu_principal(
                self.gerenciador,
                self.gerenciador_modos,
                self.gerenciador_energia,
                self.armazenamento,
                self.gerenciador_rede
            )

            limpar_tela()

            if not continuar:
                print("Encerrando o SIGIC...")
                break
