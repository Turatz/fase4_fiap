from arquivos_auxiliares.rede.gerenciador import GerenciadorRede

rede = GerenciadorRede()

print("===== LISTA DE ADJACÊNCIA =====")
print(rede.consultar_lista())

print("\n===== BUSCA EM LARGURA =====")
print(rede.percorrer_largura("armazenamento"))

print("\n===== MENOR CAMINHO =====")
resultado = rede.buscar_menor_caminho(
    "armazenamento",
    "suporte_medico"
)

print("Caminho:", resultado["caminho"])
print("Custo:", resultado["custo"])
