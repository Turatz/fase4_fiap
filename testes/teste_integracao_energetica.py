from arquivos_auxiliares.geradores.gerenciador import GerenciadorEnergia
from arquivos_auxiliares.modulos.gerenciador_modulos import GerenciadorModulos
from arquivos_auxiliares.modulos.gerenciador_modos import GerenciadorModos
from arquivos_auxiliares.energia.armazenamento import ArmazenamentoEnergia


gerenciador_energia = GerenciadorEnergia()
gerenciador_modulos = GerenciadorModulos()
gerenciador_modos = GerenciadorModos()
armazenamento = ArmazenamentoEnergia()


resultado = gerenciador_energia.executar_ciclo(
    gerenciador_modulos,
    gerenciador_modos,
    armazenamento
)


print("\n===== RELATÓRIO ENERGÉTICO DO SIGIC =====")

print(f"\nModo de operação: {resultado['modo_operacao']}")

print(f"\nProdução solar: {resultado['producao_solar']:.2f} kWh")
print(f"Produção eólica: {resultado['producao_eolica']:.2f} kWh")
print(f"Produção total: {resultado['producao_total']:.2f} kWh")

print(f"\nConsumo dos módulos: {resultado['consumo_total']:.2f} kWh")
print(f"Energia fornecida: {resultado['energia_fornecida']:.2f} kWh")
print(f"Energia não atendida: {resultado['energia_nao_atendida']:.2f} kWh")

print(f"\nTransferências da reserva: {resultado['transferencias_reserva']}")

print(f"\nEnergia no principal: {resultado['energia_principal']:.2f} kWh")
print(f"Energia na reserva: {resultado['energia_reserva']:.2f} kWh")
print(f"Energia descartada: {resultado['energia_descartada']:.2f} kWh")
