from jogador import jogador
class combate:
    def __init__(self, jog, jogadores, indice):
        self.jog: jogador = jog
        self.jogadores = jogadores
        self.indice = indice
        self.qj = len(self.jogadores)
        self.alvo: jogador | None = None

    def escolher_Alvo(self):
        alvos = []

        for i, jog in enumerate(self.jogadores):
            if i != self.indice:
                alvos.append(i)

        if not alvos:
            print("Não existem alvos disponíveis!")
            self.alvo = None
            return

        print("\nEscolha seu alvo:")

        for i in alvos:
            print(f"[{i}] {self.jogadores[i].nome}")

        while True:
            try:
                ialvo = int(input("Escolha quem você quer atacar: "))

                if ialvo in alvos:
                        break

                print("Índice inválido! Escolha um dos jogadores mostrados.")

            except ValueError:
                print("Digite um número válido!")

        self.alvo = self.jogadores[ialvo]

        print(f"{self.jog.nome} atacou {self.alvo.nome}")

    def atacar(self):
        self.escolher_Alvo()
        proteção = self.alvo.proteção
        if self.alvo is None:
            return

        d20 = self.jog.d20()

        if d20 > 10:
            d10 = self.jog.d10()
            danotot = self.jog.danotot(d10, d20) - proteção

            self.alvo.hp -= danotot
            print(f"{self.alvo.nome} tinha {proteção} de proteção")
            print(f"{self.alvo.nome} perdeu {danotot} de HP")
        else:
            print("Errou o ataque!")