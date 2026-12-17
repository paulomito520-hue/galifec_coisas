import random

class criatura:
    def __init__(self, nome, hp=30, dano=3, proteção=0, agilidade=0):
        self.nome = nome
        self.hp = hp
        self.dano = dano
        self.proteção = proteção
        self.agilidade = agilidade
        self.hp_maximo = hp

    def receber_dano(self, dano):
        dano_final = max(0, dano - self.proteção)
        self.hp = max(0, self.hp - dano_final)

        print(f"{self.nome} perdeu {dano_final} de HP!")
        print(f"HP restante: {self.hp}")

    def esta_vivo(self):
        return self.hp > 0

    @classmethod
    def gerar_criatura(cls, turno=5):
        from inimigos.monstros.mostros import monstros
        from inimigos.mistumons.mistumons import mistumons

        geradores = [
            monstros.gerar_monstro,
            mistumons.gerar_mistumon
        ]

        gerador = random.choice(geradores)

        return gerador(turno)
    def recuperar_hp(self):
        if self.hp < self.hp_maximo:
            self.hp = min(self.hp + 5, self.hp_maximo)