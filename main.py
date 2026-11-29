
from modulos.gerenciador_modulos import GerenciadorModulos
from modulos.gerenciador_modos import GerenciadorModos
from geradores.gerenciador import GerenciadorEnergia
from energia.armazenamento import ArmazenamentoEnergia
from menus.menu_principal import menu_principal


gerenciador = GerenciadorModulos()
gerenciador_modos = GerenciadorModos()
gerenciador_energia = GerenciadorEnergia()
armazenamento = ArmazenamentoEnergia()


while True:
    continuar = continuar = menu_principal(
    gerenciador,
    gerenciador_modos,
    gerenciador_energia,
    armazenamento
)
    if not continuar:
        print("Encerrando o SIGIC...")
        break
