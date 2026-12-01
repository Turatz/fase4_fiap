from arquivos_auxiliares.menus.menu_modulo import menu_gerenciar_modulos
from arquivos_auxiliares.menus.menu_modos import menu_modos
from arquivos_auxiliares.menus.menu_energia import menu_gerenciar_energia
from arquivos_auxiliares.menus.menu_rede import menu_rede


def menu_principal(
    gerenciador,
    gerenciador_modos,
    gerenciador_energia,
    armazenamento,
    gerenciador_rede
):

    print("\n===== SIGIC =====")
    print("1. Gerenciar módulos")
    print("2. Consultar infraestrutura")
    print("3. Gerenciar energia")
    print("4. Visualizar rede energética")
    print("5. Gerenciar modos de operação")
    print("0. Sair")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite uma opção numérica válida.")
        input("\nPressione ENTER para continuar...")
        return True

    match opcao:
        case 1:
            menu_gerenciar_modulos(gerenciador)

        case 2:
            print("\n===== INFRAESTRUTURA DA COLÔNIA =====")

            for nome, modulo in gerenciador.listar_modulos().items():
                print(f"\nMódulo: {modulo.nome}")
                print(f"Consumo energético: {modulo.consumo_energetico} kWh")
                print(f"Prioridade operacional: {modulo.prioridade_operacional}")
                print(f"Capacidade de armazenamento: {modulo.capacidade_armazenamento} kWh")
                print(f"Necessidade de comunicação: {modulo.necessidade_comunicacao}")
                print(f"Status: {modulo.consultar_status()}")

        case 3:
            menu_gerenciar_energia(
                gerenciador_energia,
                gerenciador,
                gerenciador_modos,
                armazenamento
            )

        case 4:
            menu_rede(gerenciador_rede)

        case 5:
            menu_modos(gerenciador_modos, gerenciador)

        case 0:
            return False

        case _:
            print("Opção inválida.")

    input("\nPressione ENTER para continuar...")
    return True
