import random


class GeradorSolar:

    def __init__(self):
        self.producao_maxima = 500
        self.exposicao_solar = None
        self.producao_atual = 0

    def calcular_producao(self):

        exposicao = random.randint(1, 100)

        self.exposicao_solar = exposicao

        self.producao_atual = (
            self.producao_maxima * exposicao
        ) / 100

        return self.producao_atual

    def consultar_dados(self):
        return {
            "producao_maxima": self.producao_maxima,
            "exposicao_solar": self.exposicao_solar,
            "producao_atual": self.producao_atual
        }
