from arquivos_auxiliares.modulos.habitacao import Habitacao
from arquivos_auxiliares.modulos.agricultura import Agricultura
from arquivos_auxiliares.modulos.laboratorio import Laboratorio
from arquivos_auxiliares.modulos.comunicacao import Comunicacao
from arquivos_auxiliares.modulos.suporte_medico import SuporteMedico
from arquivos_auxiliares.modulos.producao_oxigenio import ProducaoOxigenio


class GerenciadorModulos:

    def __init__(self):
        self.modulos = {
            "habitacao": Habitacao(),
            "agricultura": Agricultura(),
            "laboratorio": Laboratorio(),
            "comunicacao": Comunicacao(),
            "suporte_medico": SuporteMedico(),
            "producao_oxigenio": ProducaoOxigenio()
        }
        self.consumos_originais = {
          nome: modulo.consumo_energetico
           for nome, modulo in self.modulos.items()
        }

    def listar_modulos(self):
        return self.modulos

    def buscar_modulo(self, identificador):
        return self.modulos.get(identificador)

    
    def calcular_consumo_total(self):

        consumo_total = 0

        for modulo in self.modulos.values():

            if modulo.consultar_status() == "ativo":
                consumo_total += modulo.consumo_energetico

        return consumo_total

    def atualizar_consumo_original(self, identificador, novo_consumo):

        if identificador not in self.modulos:
            raise ValueError("Módulo não encontrado.")

        self.consumos_originais[identificador] = novo_consumo


    def aplicar_modo(self, modo):

        """
            Modelo matemático do consumo energético:

            C(m) = soma de c_i * (1 - r_m),
            para i pertencente ao conjunto A_m.

            A_m: conjunto de módulos ativos no modo operacional m.
            c_i: consumo original do módulo i.
            r_m: percentual de redução do modo operacional.
            C(m): consumo total dos módulos ativos.

            No modo de emergência, apenas os módulos essenciais
            permanecem ativos.
        """

        reducoes = {
        "normal": 0,
        "economico": 0.20,
        "emergencia": 0.50
        }

        if modo not in reducoes:
            raise ValueError("Modo de operação inválido.")

        reducao = reducoes[modo]

        modulos_essenciais = [
            "producao_oxigenio",
            "habitacao",
            "agricultura",
            "suporte_medico"
        ]

        for nome, modulo in self.modulos.items():

            consumo_original = self.consumos_originais[nome]

            modulo.consumo_energetico = round(
                consumo_original * (1 - reducao), 2
            )

            if modo == "emergencia":
                if nome in modulos_essenciais:
                    modulo.ativar()
                else:
                    modulo.desativar()
            else:
                modulo.ativar()

