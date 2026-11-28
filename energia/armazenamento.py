class ArmazenamentoEnergia:

    def __init__(self):
        self.capacidade_principal = 1000
        self.capacidade_reserva = 3000

        self.energia_principal = 0
        self.energia_reserva = 0

    def armazenar_energia(self, quantidade):

        if quantidade < 0:
            raise ValueError("A energia não pode ser negativa.")

        espaco_principal = (
            self.capacidade_principal - self.energia_principal
        )

        armazenada_principal = min(quantidade, espaco_principal)

        self.energia_principal += armazenada_principal

        restante = quantidade - armazenada_principal

        espaco_reserva = (
            self.capacidade_reserva - self.energia_reserva
        )

        armazenada_reserva = min(restante, espaco_reserva)

        self.energia_reserva += armazenada_reserva

        energia_descartada = restante - armazenada_reserva

        return {
            "principal": armazenada_principal,
            "reserva": armazenada_reserva,
            "descartada": energia_descartada
        }

    def transferir_reserva(self):

        if self.energia_principal > 0:
            return 0

        quantidade = min(
            200,
            self.energia_reserva,
            self.capacidade_principal - self.energia_principal
        )

        self.energia_reserva -= quantidade
        self.energia_principal += quantidade

        return quantidade

    def fornecer_energia(self, quantidade):

        if quantidade < 0:
            raise ValueError("O consumo não pode ser negativo.")

        energia_fornecida = 0
        transferencias = 0

        while energia_fornecida < quantidade:

            if self.energia_principal == 0:

                transferencia = self.transferir_reserva()

                if transferencia == 0:
                    break

                transferencias += 1

            disponivel = self.energia_principal

            necessario = quantidade - energia_fornecida

            consumo = min(disponivel, necessario)

            self.energia_principal -= consumo
            energia_fornecida += consumo

        return {
            "energia_fornecida": energia_fornecida,
            "energia_nao_atendida": quantidade - energia_fornecida,
            "transferencias_reserva": transferencias
        }

    
    def processar_ciclo(self, producao, consumo):

        if producao < 0 or consumo < 0:
            raise ValueError("Produção e consumo não podem ser negativos.")

        energia_disponivel = self.energia_principal + producao

        self.energia_principal = 0

        energia_fornecida = min(energia_disponivel, consumo)
        energia_disponivel -= energia_fornecida

        transferencias = 0

        while energia_fornecida < consumo:

            transferencia = self.transferir_reserva()

            if transferencia == 0:
                break

            transferencias += 1

            necessario = consumo - energia_fornecida

            fornecido = min(self.energia_principal, necessario)

            self.energia_principal -= fornecido
            energia_fornecida += fornecido

        energia_restante = (
            energia_disponivel + self.energia_principal
        )

        self.energia_principal = 0

        armazenamento = self.armazenar_energia(energia_restante)

        return {
            "producao": producao,
            "consumo": consumo,
            "energia_fornecida": energia_fornecida,
            "energia_nao_atendida": consumo - energia_fornecida,
            "transferencias_reserva": transferencias,
            "energia_armazenada_principal": armazenamento["principal"],
            "energia_armazenada_reserva": armazenamento["reserva"],
            "energia_descartada": armazenamento["descartada"]
        }


    def consultar_armazenamento(self):

        return {
            "energia_principal": self.energia_principal,
            "energia_reserva": self.energia_reserva,
            "capacidade_principal": self.capacidade_principal,
            "capacidade_reserva": self.capacidade_reserva
        }
