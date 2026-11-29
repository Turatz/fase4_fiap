class Grafo:

    def __init__(self):
        self.lista_adjacencia = {}
        self.matriz_adjacencia = []
        self.vertices = []

    def adicionar_vertice(self, nome):

        if nome not in self.lista_adjacencia:
            self.vertices.append(nome)
            self.lista_adjacencia[nome] = {}

            for linha in self.matriz_adjacencia:
                linha.append(0)

            nova_linha = [0] * len(self.vertices)
            self.matriz_adjacencia.append(nova_linha)

    def adicionar_aresta(self, origem, destino, peso):

        if origem not in self.lista_adjacencia:
            raise ValueError("Módulo de origem não encontrado.")

        if destino not in self.lista_adjacencia:
            raise ValueError("Módulo de destino não encontrado.")

        if peso <= 0:
            raise ValueError("O peso deve ser positivo.")

        indice_origem = self.vertices.index(origem)
        indice_destino = self.vertices.index(destino)

        self.lista_adjacencia[origem][destino] = peso
        self.lista_adjacencia[destino][origem] = peso

        self.matriz_adjacencia[indice_origem][indice_destino] = peso
        self.matriz_adjacencia[indice_destino][indice_origem] = peso

    def consultar_lista_adjacencia(self):
        return self.lista_adjacencia

    def consultar_matriz_adjacencia(self):
        return self.matriz_adjacencia
