
from random import choice, choices
from inimigos.criaturas import criatura
from materiais.drops import drops
class monstros(criatura):
    dificuldade = {
        "facil": 1,
        "medio": 1.75,
        "dificil": 2.75
    }

    def __init__(self, nome, hp=30, dano=0, proteção=0,
                 agilidade=0, classe=None, raridade=None):

        super().__init__(nome, hp, dano, proteção, agilidade)

        self.classe = classe
        self.raridade = raridade

    @classmethod
    def gerar_monstro(cls, turno=2):
        dano_base = 2
        nomes_monstros = ["goblin", "orc", "slime"]
        pesos = [70, 25, 5]

        nome_monstro = choice(nomes_monstros)

        raridade = choices(
            list(cls.dificuldade.keys()),
            weights=pesos,
            k=1
        )[0]

        multiplicador = cls.dificuldade[raridade]

        dano = int(multiplicador * dano_base)
        hp = int(30 * multiplicador)

        return cls(
            nome=nome_monstro,
            hp=hp,
            dano=dano,
            agilidade=0,
            raridade=raridade
        )