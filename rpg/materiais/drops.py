from random import random
from materiais.materiais import materiais_disponiveis

class drops:

    @staticmethod
    def gerar_drops(tabela):
        itens = []

        for nome, chance in tabela.items():
            sorteio = random()

            if sorteio < chance:
                item = materiais_disponiveis[nome]
                itens.append(item)

        return itens