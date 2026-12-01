from arquivos_auxiliares.rede.grafo import Grafo
from arquivos_auxiliares.rede.algoritmos import identificar_conexoes_criticas


grafo = Grafo()

grafo.adicionar_vertice("armazenamento")
grafo.adicionar_vertice("habitacao")
grafo.adicionar_vertice("suporte_medico")

grafo.adicionar_aresta("armazenamento", "habitacao", 10)
grafo.adicionar_aresta("habitacao", "suporte_medico", 5)

resultado = identificar_conexoes_criticas(grafo)

print("\n===== TESTE CONTROLADO =====")

for conexao in resultado:
    print(
        f"{conexao['origem']} <-> "
        f"{conexao['destino']} | "
        f"Peso: {conexao['peso']}"
    )
