from arquivos_auxiliares.geradores.solar import GeradorSolar
from arquivos_auxiliares.geradores.eolica import GeradorEolico


class GerenciadorEnergia:

    def __init__(self):
        self.gerador_solar = GeradorSolar()
        self.gerador_eolico = GeradorEolico()
        self.producao_total = 0

    def gerar_energia(self):

        producao_solar = self.gerador_solar.calcular_producao()
        producao_eolica = self.gerador_eolico.calcular_producao()

        self.producao_total = producao_solar + producao_eolica

        return self.producao_total

    def consultar_producao(self):

        return {
            "producao_solar": self.gerador_solar.producao_atual,
            "producao_eolica": self.gerador_eolico.producao_atual,
            "producao_total": self.producao_total
        }

   
    def executar_ciclo(
        self,
        gerenciador_modulos,
        gerenciador_modos,
        armazenamento
    ):

        self.gerar_energia()

        energia_percentual = (
            armazenamento.energia_principal
            / armazenamento.capacidade_principal
        ) * 100

        modo = gerenciador_modos.atualizar_modo(
            energia_percentual
        )

        gerenciador_modulos.aplicar_modo(modo)

        producao = self.consultar_producao()

        consumo = gerenciador_modulos.calcular_consumo_total()

        resultado = armazenamento.processar_ciclo(
            self.producao_total,
            consumo
        )

        resultado.update(producao)
        resultado["consumo_total"] = consumo
        resultado["modo_operacao"] = modo

        resultado.update(armazenamento.consultar_armazenamento())

        return resultado
