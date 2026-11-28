import random


class GeradorEolico:

    def __init__(self):
        self.producao_maxima = 500
        self.intensidade_vento = None
        self.producao_atual = 0

    def calcular_producao(self):

        intensidade = random.randint(1, 100)

        self.intensidade_vento = intensidade

        self.producao_atual = (
            self.producao_maxima * intensidade
        ) / 100

        return self.producao_atual

    def consultar_dados(self):
        return {
            "producao_maxima": self.producao_maxima,
            "intensidade_vento": self.intensidade_vento,
            "producao_atual": self.producao_atual
        }
