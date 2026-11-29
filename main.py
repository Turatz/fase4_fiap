from modulos.gerenciador_modulos import GerenciadorModulos
from modulos.gerenciador_modos import GerenciadorModos
from geradores.gerenciador import GerenciadorEnergia
from energia.armazenamento import ArmazenamentoEnergia
from rede.gerenciador import GerenciadorRede
from menus.menu_principal import menu_principal


gerenciador = GerenciadorModulos()
gerenciador_modos = GerenciadorModos()
gerenciador_energia = GerenciadorEnergia()
armazenamento = ArmazenamentoEnergia()
gerenciador_rede = GerenciadorRede()


while True:
    continuar = menu_principal(
        gerenciador,
        gerenciador_modos,
        gerenciador_energia,
        armazenamento,
        gerenciador_rede
    )

    if not continuar:
        print("Encerrando o SIGIC...")
        break
