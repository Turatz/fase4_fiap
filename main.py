from modulos.gerenciador_modulos import GerenciadorModulos
from modulos.gerenciador_modos import GerenciadorModos
from geradores.gerenciador import GerenciadorEnergia
from energia.armazenamento import ArmazenamentoEnergia
from rede.gerenciador import GerenciadorRede
from sistema_central.sigic import SIGIC


gerenciador = GerenciadorModulos()
gerenciador_modos = GerenciadorModos()
gerenciador_energia = GerenciadorEnergia()
armazenamento = ArmazenamentoEnergia()
gerenciador_rede = GerenciadorRede()

sistema = SIGIC(
    gerenciador,
    gerenciador_modos,
    gerenciador_energia,
    armazenamento,
    gerenciador_rede
)

sistema.executar()
