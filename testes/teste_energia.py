
from arquivos_auxiliares.geradores.gerenciador import GerenciadorEnergia

gerenciador = GerenciadorEnergia()

print("===== TESTE DO GERENCIADOR DE ENERGIA =====")

for ciclo in range(1, 6):

    gerenciador.gerar_energia()
    dados = gerenciador.consultar_producao()

    print(f"\nCiclo {ciclo}")
    print(f"Produção solar: {dados['producao_solar']:.2f} kWh")
    print(f"Produção eólica: {dados['producao_eolica']:.2f} kWh")
    print(f"Produção total: {dados['producao_total']:.2f} kWh")
