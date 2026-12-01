from arquivos_auxiliares.modulos.gerenciador_modulos import GerenciadorModulos


gerenciador = GerenciadorModulos()

modos = ["normal", "economico", "emergencia"]

for modo in modos:

    gerenciador.aplicar_modo(modo)

    print(f"\n===== MODO {modo.upper()} =====")

    for nome, modulo in gerenciador.listar_modulos().items():
        print(
            f"{nome}: "
            f"{modulo.consultar_status()} | "
            f"{modulo.consumo_energetico} kWh"
        )

    print(
        "Consumo total:",
        gerenciador.calcular_consumo_total(),
        "kWh"
    )
