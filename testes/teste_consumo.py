from arquivos_auxiliares.modulos.gerenciador_modulos import GerenciadorModulos

gerenciador = GerenciadorModulos()

print("===== CONSUMO ENERGÉTICO DOS MÓDULOS =====")

for identificador, modulo in gerenciador.listar_modulos().items():

    print(
        f"{modulo.nome}: "
        f"{modulo.consumo_energetico} kWh "
        f"| Status: {modulo.consultar_status()}"
    )

consumo_total = gerenciador.calcular_consumo_total()

print("\nConsumo total da colônia:")
print(f"{consumo_total} kWh")
