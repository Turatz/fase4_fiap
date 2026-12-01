
from arquivos_auxiliares.energia.armazenamento import ArmazenamentoEnergia

armazenamento = ArmazenamentoEnergia()

# Simular energia armazenada
armazenamento.energia_principal = 100
armazenamento.energia_reserva = 1000

print("===== TESTE DE FORNECIMENTO DE ENERGIA =====")

resultado = armazenamento.fornecer_energia(450)

print(f"\nEnergia fornecida: {resultado['energia_fornecida']} kWh")
print(f"Energia não atendida: {resultado['energia_nao_atendida']} kWh")
print(f"Transferências da reserva: {resultado['transferencias_reserva']}")

dados = armazenamento.consultar_armazenamento()

print(f"\nEnergia no principal: {dados['energia_principal']} kWh")
print(f"Energia na reserva: {dados['energia_reserva']} kWh")
