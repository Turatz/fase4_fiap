def exibir_modulos_disponiveis(gerenciador_rede):
    print("\nMódulos disponíveis:")

    for modulo in gerenciador_rede.consultar_lista():
        print(f"- {modulo}")


def menu_rede(gerenciador_rede):

    while True:
        print("\n===== REDE ENERGÉTICA =====")
        print("1. Consultar lista de adjacência")
        print("2. Consultar matriz de adjacência")
        print("3. Busca em largura (BFS)")
        print("4. Busca em profundidade (DFS)")
        print("5. Encontrar menor caminho (Dijkstra)")
        print("6. Identificar conexões críticas")
        print("0. Voltar")

        opcao = input("Escolha uma opção: ")

        match opcao:
            case "1":
                print("\n===== LISTA DE ADJACÊNCIA =====")
                print(gerenciador_rede.consultar_lista())

            case "2":
                print("\n===== MATRIZ DE ADJACÊNCIA =====")

                for linha in gerenciador_rede.consultar_matriz():
                    print(linha)

            case "3":
                exibir_modulos_disponiveis(gerenciador_rede)
                inicio = input("\nDigite o módulo inicial: ")

                try:
                    resultado = gerenciador_rede.percorrer_largura(inicio)
                    print("\nOrdem de visitação:", resultado)
                except ValueError as erro:
                    print(erro)

            case "4":
                exibir_modulos_disponiveis(gerenciador_rede)
                inicio = input("\nDigite o módulo inicial: ")

                try:
                    resultado = gerenciador_rede.percorrer_profundidade(inicio)
                    print("\nOrdem de visitação:", resultado)
                except ValueError as erro:
                    print(erro)

            case "5":
                exibir_modulos_disponiveis(gerenciador_rede)
                origem = input("\nDigite o módulo de origem: ")
                destino = input("Digite o módulo de destino: ")

                try:
                    resultado = gerenciador_rede.buscar_menor_caminho(
                        origem,
                        destino
                    )

                    if resultado["caminho"]:
                        print("\nMenor caminho:", resultado["caminho"])
                        print(f"Distância total: {resultado['custo']} km")
                    else:
                        print("\nNão existe caminho entre os módulos.")

                except ValueError as erro:
                    print(erro)

            case "6":
                resultado = gerenciador_rede.consultar_conexoes_criticas()

                print("\n===== CONEXÕES CRÍTICAS =====")

                if resultado:
                    for conexao in resultado:
                        print(
                            f"{conexao['origem']} <-> "
                            f"{conexao['destino']} | "
                            f"Peso: {conexao['peso']}"
                        )
                else:
                    print("Nenhuma conexão crítica encontrada.")

            case "0":
                break

            case _:
                print("Opção inválida.")
