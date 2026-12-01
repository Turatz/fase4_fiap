def menu_gerenciar_energia(
    gerenciador_energia,
    gerenciador_modulos,
    gerenciador_modos,
    armazenamento
):

    resultado = gerenciador_energia.executar_ciclo(
        gerenciador_modulos,
        gerenciador_modos,
        armazenamento
    )

    print("\n===== RELATÓRIO ENERGÉTICO =====")

    print(f"Modo de operação: {resultado['modo_operacao']}")
    print(f"Produção solar: {resultado['producao_solar']:.2f} kWh")
    print(f"Produção eólica: {resultado['producao_eolica']:.2f} kWh")
    print(f"Produção total: {resultado['producao_total']:.2f} kWh")
    print(f"Consumo total: {resultado['consumo_total']:.2f} kWh")
    print(f"Energia fornecida: {resultado['energia_fornecida']:.2f} kWh")
    print(f"Energia não atendida: {resultado['energia_nao_atendida']:.2f} kWh")
    print(f"Energia principal: {resultado['energia_principal']:.2f} kWh")
    print(f"Energia reserva: {resultado['energia_reserva']:.2f} kWh")
    print(f"Energia descartada: {resultado['energia_descartada']:.2f} kWh")
