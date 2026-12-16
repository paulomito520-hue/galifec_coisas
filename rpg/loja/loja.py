
from equipamento.equipamentos import equipamento
from jogador import jogador
from time import sleep
from random import randint
from random import choice


class loja:
    def __init__(self):
        self.estoque: list[equipamento] = []
        self.slot = 4
        self.preço_slot = 3
        self.turno = 1

        self.atualizar_loja()

    def entrar_loja(self, jog: jogador):
        while True:
            self.mostrar_loja(jog)

            if not self.compra(jog):
                break

    def tem_moeda(self, jog: jogador, valor):
        if jog.moedas < valor:
            print("Moedas insuficientes!")
            return False

        jog.moedas -= valor
        return True

    def novo_equipamento(self):
        equip = choice([equipamento.gerar_arma(self.turno),equipamento.gerar_armadura(self.turno),equipamento.gerar_poção_de_cura(self.turno),equipamento.gerar_anel(self.turno)])
        self.estoque.append(equip)
    def atualizar_loja(self):
        print("Loja atualizada!")
        sleep(0.6)

        self.estoque = []

        for c in range(self.slot):
            self.novo_equipamento()

    def chance_atulizar_loja(self):
        fim = 3

        if self.turno >= 15:
            fim = 2
            print("50% de chance de atualizar a loja!")
            sleep(1)

            chance = randint(1, fim)

            if chance == 1:
                self.atualizar_loja()

    def mostrar_loja(self, jog: jogador):
        print("\n==== LOJA ====")

        if self.estoque:
            for i, e in enumerate(self.estoque):
                print(
    f"[{i}] {e.nome} {e.raridade} | "
    f"Tipo: {e.tipo} | "
    f"Dano: {e.dano} | "
    f"Proteção: {e.proteção} | "
    f"Valor: {e.valor} moedas"
)   
        else:
            print("Nenhum equipamento na loja!")

        print("-=" * 30)
        print(f"[-3] Comprar +1 slot ({self.preço_slot} moedas)")
        print("[-2] Atualizar loja (5 moedas)")
        print("[-1] Sair")
        print(f"Suas moedas: {jog.moedas}")

    def compra(self, jog: jogador):
        while True:
            try:
                indice = int(input("Sua opção: "))

                if indice in [-3, -2, -1]:
                    break

                if 0 <= indice < len(self.estoque):
                    break

                print("Opção inválida!")

            except ValueError:
                print("Digite um número válido!")

        if indice == -1:
            return False

        elif indice == -2:
            if self.tem_moeda(jog=jog, valor=5):
                self.atualizar_loja()

        elif indice == -3:
            if self.tem_moeda(jog=jog, valor=self.preço_slot):
                self.slot += 1
                self.preço_slot += 2
                self.novo_equipamento()

        else:
            item = self.estoque[indice]

            if self.tem_moeda(jog=jog, valor=item.valor):
                if item.tipo == "poção":
                    jog.pocoes + 1
                jog.adicionar_item_inventario(item)
                self.estoque.remove(item)
                print(f"Você comprou {item.nome}!")

        return True
