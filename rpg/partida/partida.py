from jogador import jogador
from random import randint
class partida:
    def __init__(self,jogadores):
        self.jogadores = jogadores
        self.mortos =[]

    @classmethod
    def registrar_jogadores(clas,qj,hp):
        jogadores = []
        for i in range(qj):
            nome = f"jogador {i + 1}"
            jogadores.append(jogador(nome,hp))

        return jogadores

    def verificar_mortos(self):
        for jog in self.jogadores[:]:
            if jog.hp <= 0:
                print(f"{jog.nome}: morreu!")
                self.mortos.append(jog)
                self.jogadores.remove(jog)
    def lista_de_mortos(self):
        print("\n--- JOGADORES VIVOS ---")

        for jog in self.jogadores:
            print(f"{jog.nome} - HP: {jog.hp}")

        print("\n--- JOGADORES MORTOS ---")

        for morto in self.mortos:
           print(morto.nome)
    def ganhar_moeda(self, jog, rodada):
        moedamax = int(4 + rodada / 4)
        fim = 3

        moeda = randint(1, moedamax)
        chance = randint(1, fim)

        if chance == 1:
            print(f"{jog.nome} ganhou {moeda} moedas!!!")
            jog.moedas += moeda