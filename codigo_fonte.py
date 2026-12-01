from arquivos_auxiliares.modulos.gerenciador_modulos import GerenciadorModulos
from arquivos_auxiliares.modulos.gerenciador_modos import GerenciadorModos
from arquivos_auxiliares.geradores.gerenciador import GerenciadorEnergia
from arquivos_auxiliares.energia.armazenamento import ArmazenamentoEnergia
from arquivos_auxiliares.rede.gerenciador import GerenciadorRede
from arquivos_auxiliares.sistema_central.sigic import SIGIC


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
