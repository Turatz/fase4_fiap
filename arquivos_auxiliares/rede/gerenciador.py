from arquivos_auxiliares.rede.grafo import Grafo
from arquivos_auxiliares.rede.algoritmos import (
    busca_largura,
    busca_profundidade,
    dijkstra,
    identificar_conexoes_criticas
)


class GerenciadorRede:

    def __init__(self):
        self.grafo = Grafo()
        self._configurar_rede()

    def _configurar_rede(self):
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
            self.grafo.adicionar_vertice(modulo)

        # Pesos representam distâncias simuladas em quilômetros (km).
        # O Dijkstra utiliza essas distâncias para encontrar a rota mais curta.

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
            self.grafo.adicionar_aresta(origem, destino, peso)

    def consultar_lista(self):
        return self.grafo.consultar_lista_adjacencia()

    def consultar_matriz(self):
        return self.grafo.consultar_matriz_adjacencia()

    def percorrer_largura(self, inicio):
        return busca_largura(self.grafo, inicio)

    def percorrer_profundidade(self, inicio):
        return busca_profundidade(self.grafo, inicio)

    def buscar_menor_caminho(self, origem, destino):
        return dijkstra(self.grafo, origem, destino)

    def consultar_conexoes_criticas(self):
        return identificar_conexoes_criticas(self.grafo)
