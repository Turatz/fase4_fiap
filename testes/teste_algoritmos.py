from arquivos_auxiliares.rede.grafo import Grafo
from arquivos_auxiliares.rede.algoritmos import (
    busca_largura,
    busca_profundidade,
    dijkstra
)


grafo = Grafo()

# Adicionando os vértices
modulos = [
    "armazenamento",
    "habitacao",
    "agricultura",
    "laboratorio",
    "comunicacao",
    "suporte_medico",
    "producao_oxigenio"
]

for modulo in modulos:
    grafo.adicionar_vertice(modulo)


# Adicionando as conexões da rede
conexoes = [
    ("armazenamento", "habitacao", 10),
    ("armazenamento", "agricultura", 15),
    ("armazenamento", "producao_oxigenio", 8),
    ("habitacao", "suporte_medico", 5),
    ("habitacao", "comunicacao", 12),
    ("agricultura", "laboratorio", 7),
    ("agricultura", "producao_oxigenio", 10),
    ("comunicacao", "laboratorio", 6),
    ("comunicacao", "suporte_medico", 9),
    ("suporte_medico", "producao_oxigenio", 4)
]

for origem, destino, peso in conexoes:
    grafo.adicionar_aresta(origem, destino, peso)


# Testando BFS
print("\n===== BUSCA EM LARGURA =====")
print(busca_largura(grafo, "armazenamento"))


# Testando DFS
print("\n===== BUSCA EM PROFUNDIDADE =====")
print(busca_profundidade(grafo, "armazenamento"))


# Testando Dijkstra
print("\n===== MENOR CAMINHO =====")

resultado = dijkstra(
    grafo,
    "armazenamento",
    "suporte_medico"
)

print("Caminho:", resultado["caminho"])
print("Custo total:", resultado["custo"])
