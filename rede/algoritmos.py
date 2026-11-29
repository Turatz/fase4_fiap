from collections import deque
import heapq


def busca_largura(grafo, inicio):
    if inicio not in grafo.lista_adjacencia:
        raise ValueError("Módulo não encontrado na rede.")

    visitados = []
    fila = deque([inicio])

    while fila:
        vertice = fila.popleft()

        if vertice not in visitados:
            visitados.append(vertice)

            for vizinho in grafo.lista_adjacencia[vertice]:
                if vizinho not in visitados:
                    fila.append(vizinho)

    return visitados


def busca_profundidade(grafo, inicio):
    if inicio not in grafo.lista_adjacencia:
        raise ValueError("Módulo não encontrado na rede.")

    visitados = []
    pilha = [inicio]

    while pilha:
        vertice = pilha.pop()

        if vertice not in visitados:
            visitados.append(vertice)

            vizinhos = list(
                grafo.lista_adjacencia[vertice].keys()
            )

            pilha.extend(reversed(vizinhos))

    return visitados


def dijkstra(grafo, origem, destino):
    if origem not in grafo.lista_adjacencia:
        raise ValueError("Módulo de origem não encontrado.")

    if destino not in grafo.lista_adjacencia:
        raise ValueError("Módulo de destino não encontrado.")

    distancias = {
        vertice: float("inf")
        for vertice in grafo.vertices
    }

    anteriores = {
        vertice: None
        for vertice in grafo.vertices
    }

    distancias[origem] = 0

    fila = [(0, origem)]

    while fila:
        distancia_atual, atual = heapq.heappop(fila)

        if distancia_atual > distancias[atual]:
            continue

        if atual == destino:
            break

        for vizinho, peso in grafo.lista_adjacencia[atual].items():
            nova_distancia = distancia_atual + peso

            if nova_distancia < distancias[vizinho]:
                distancias[vizinho] = nova_distancia
                anteriores[vizinho] = atual

                heapq.heappush(
                    fila,
                    (nova_distancia, vizinho)
                )

    if distancias[destino] == float("inf"):
        return {
            "caminho": [],
            "custo": None
        }

    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = anteriores[atual]

    caminho.reverse()

    return {
        "caminho": caminho,
        "custo": distancias[destino]
    }
