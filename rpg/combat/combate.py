
from random import choice, randint
from inimigos.criaturas import criatura
from materiais.drops import drops


class combate:

    def __init__(self, jog):
        self.jog = jog

        # Estoque de inimigos desta batalha
        self.ini: list[criatura] = []

        self.alvo: criatura | None = None
    # Adiciona um inimigo ao estoque
    def gerar_drop(self, inimigo):
        print("ENTROU NO GERADOR DE DROPS")

        itens = []

        if inimigo.nome == "slime":
            tabela_drops = {
                "gel": 0.5
            }
            itens = drops.gerar_drops(tabela_drops)
        if inimigo.nome == "galhin":
            tabela_drops = {
                "galho": 0.5
            }

            itens = drops.gerar_drops(tabela_drops)

        if itens:
            print(f"\n{inimigo.nome} deixou:")

            for item in itens:
                print(f"- {item.nome}")
                self.jog.adicionar_item_inventario(item)

        else:
            print(f"\n{inimigo.nome} não deixou nenhum material.")
    def adicionar_inimigo(self, inimigo: criatura):
        self.ini.append(inimigo)

    # Remove um inimigo do estoque
    def remover_inimigo(self, inimigo: criatura):
        if inimigo in self.ini:
            self.ini.remove(inimigo)

    # Mostra todos os inimigos
    def mostrar_inimigos(self):
        print("\n=== INIMIGOS DA BATALHA ===")

        if not self.ini:
            print("Não existem inimigos!")
            return

        for i, inimigo in enumerate(self.ini):
            if inimigo.esta_vivo():
                print(
                    f"[{i}] {inimigo.nome} | "
                    f"HP: {inimigo.hp} | "
                    f"Dano: {inimigo.dano}"
                )
            else:
                print(f"[{i}] {inimigo.nome} | DERROTADO")

    # Gera inimigos aleatoriamente
    def gerar_inimigos(self):
        qi = choice([1,2,3,4])

        for i in range(qi):
            inimigo = criatura.gerar_criatura()
            self.adicionar_inimigo(inimigo)

        print(f"\nForam gerados {qi} inimigos!")

        self.mostrar_inimigos()

    # Escolhe o alvo
    def escolher_Alvo(self):
        alvos = []

        for i, inimigo in enumerate(self.ini):
            if inimigo.esta_vivo():
                alvos.append(i)

        if not alvos:
            self.gerar_inimigos()
            return

        print("\n=== ESCOLHA SEU ALVO ===")

        for i in alvos:
            inimigo = self.ini[i]

            print(
                f"[{i}] {inimigo.nome} | "
                f"HP: {inimigo.hp}"
            )

        while True:
            try:
                ialvo = int(input("Escolha quem você quer atacar: "))

                if ialvo in alvos:
                    break

                print("Índice inválido!")

            except ValueError:
                print("Digite um número válido!")

        self.alvo = self.ini[ialvo]

        print(f"\n{self.jog.nome} atacou {self.alvo.nome}!")

    # Ataque do jogador
    def atacar(self):
        self.escolher_Alvo()

        if self.alvo is None:
            return

        d20 = self.jog.d20()

        if d20 > 10:
            d10 = self.jog.d10()

            dano = self.jog.danotot(d10, d20)

            self.alvo.receber_dano(dano)

            if not self.alvo.esta_vivo():
                print(f"{self.alvo.nome} foi derrotado!")

        else:
            print("Errou o ataque!")

        self.mostrar_inimigos()

    # Verifica se ainda existem inimigos vivos
    def verificar_inimigos(self):
        vivos = False

        for inimigo in self.ini:
            if inimigo.esta_vivo():
                vivos = True
            elif not getattr(inimigo, "drop_gerado", False):
                inimigo.drop_gerado = True
                self.gerar_drop(inimigo)

        return vivos
    def vez_inimigos(self, jogadores):
        print("\n========== VEZ DOS INIMIGOS ==========")

        for inimigo in self.ini:
            if not inimigo.esta_vivo():
                continue

        # Escolhe um jogador vivo aleatório
            alvos = [jog for jog in jogadores if jog.hp > 0]

            if not alvos:
                print("Todos os jogadores foram derrotados!")
                return

            alvo = choice(alvos)
            dt: int = inimigo.dano - alvo.proteção
            if dt <= 0:
                print(f"{alvo.nome} bloqueou o ataque de {inimigo.nome}!")
            else:
                alvo.hp -= dt
                print(f"\n{inimigo.nome} atacou {alvo.nome} com {dt} de dano!")
                print(f"HP restante de {alvo.nome}: {alvo.hp}")
    def inimigos_vivos(self):
        if not self.verificar_inimigos():
            print("Todos os inimigos foram derrotados!")
            self.ini.clear()
            self.gerar_inimigos()
    def capturar(self):
        self.escolher_Alvo()

        if self.alvo is None:
            return

        print(f"\nTentando capturar {self.alvo.nome}...")

        porcentagem_hp = (self.alvo.hp / self.alvo.hp_maximo) * 100

        if porcentagem_hp <= 10:
            chance = 90
        elif porcentagem_hp <= 25:
            chance = 70
        elif porcentagem_hp <= 50:
            chance = 50
        elif porcentagem_hp <= 75:
            chance = 30
        else:
            chance = 10

        print(f"Chance de captura: {chance}%")

        sorteio = randint(1, 100)

        if sorteio <= chance:
            self.jog.adicionar_criatura_capturada(self.alvo)
            self.ini.remove(self.alvo)
            self.alvo = None
        else:
            print(f"{self.alvo.nome} escapou da captura!")
            self.alvo = None