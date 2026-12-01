from arquivos_auxiliares.rede.grafo import Grafo


grafo = Grafo()

grafo.adicionar_vertice("armazenamento")
grafo.adicionar_vertice("habitacao")
grafo.adicionar_vertice("agricultura")

grafo.adicionar_aresta("armazenamento", "habitacao", 10)
grafo.adicionar_aresta("armazenamento", "agricultura", 15)

print("Lista de adjacência:")
print(grafo.consultar_lista_adjacencia())

print("\nMatriz de adjacência:")
for linha in grafo.consultar_matriz_adjacencia():
    print(linha)
