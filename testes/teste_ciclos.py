from arquivos_auxiliares.energia.armazenamento import ArmazenamentoEnergia


def executar_teste(titulo, energia_principal, energia_reserva, producao, consumo):

    armazenamento = ArmazenamentoEnergia()

    armazenamento.energia_principal = energia_principal
    armazenamento.energia_reserva = energia_reserva

    resultado = armazenamento.processar_ciclo(producao, consumo)
    dados = armazenamento.consultar_armazenamento()

    print(f"\n===== {titulo} =====")
    print(f"Produção: {resultado['producao']} kWh")
    print(f"Consumo: {resultado['consumo']} kWh")
    print(f"Energia fornecida: {resultado['energia_fornecida']} kWh")
    print(f"Energia não atendida: {resultado['energia_nao_atendida']} kWh")
    print(f"Transferências da reserva: {resultado['transferencias_reserva']}")
    print(f"Principal: {dados['energia_principal']} kWh")
    print(f"Reserva: {dados['energia_reserva']} kWh")
    print(f"Energia descartada: {resultado['energia_descartada']} kWh")


executar_teste(
    "TESTE 1 - PRODUÇÃO SUPERIOR AO CONSUMO",
    0, 0, 500, 370
)

executar_teste(
    "TESTE 2 - UTILIZAÇÃO DA RESERVA",
    0, 1000, 200, 370
)

executar_teste(
    "TESTE 3 - ENERGIA INSUFICIENTE",
    0, 100, 100, 370
)

executar_teste(
    "TESTE 4 - RESERVATÓRIOS CHEIOS",
    1000, 3000, 500, 0
)
