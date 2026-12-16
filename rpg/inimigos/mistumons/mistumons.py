from random import choice, choices
from inimigos.criaturas import criatura

class mistumons(criatura):
    # restante da sua classe
    dificuldade = {
        "facil" : 1,
        "medio" : 1.75,
        "dificil" : 2.75
    }
    def __init__(self, nome,hp=30, dano=0, proteção=0, agilidade=0, classe=None, raridade=None):
        super().__init__(nome, hp, dano, proteção, agilidade)
        self.classe = classe
        self.raridade = raridade
    @classmethod
    def gerar_mistumon(cls, turno=2):

        dano_base = 3
        nomes_mistumons = ["galhin", "preda", "forla"]
        pesos = [70, 25,5]

        nome_mistumon = choice(nomes_mistumons)
        raridade = choices(
            list(cls.dificuldade.keys()),
            weights=pesos,
            k=1
        )[0]

        multiplicador = cls.dificuldade[raridade]

        dano = int(multiplicador * dano_base)

        return cls(
            nome=nome_mistumon,
            dano=dano,
            agilidade=0,
            raridade=raridade
        )