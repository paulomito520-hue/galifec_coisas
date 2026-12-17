from random import randint
from time import sleep
from equipamento.equipamentos import equipamento
from inimigos.criaturas import criatura
class jogador:
    def __init__(self,nome,hp):
        self.nome = nome
        self.hp = hp
        self.danobase = 0
        self.agilidadebase = 1
        self.inventario = []
        self.criaturas_capturadas = []
        self.moedas = 6
        self.proteção = 0
        self.pocoes = 0
        self.hp_maximo = hp
        self.criatura_ativa = None
        #slots
        self.arma:equipamento = None
        self.anel:equipamento = None
        self.armadura:equipamento = None

    def d10 (self) :
        print("rolando o ataque 🎲 . . .")
        sleep(0.5)
        d10 = randint(1, 10)
        print(d10)
        return d10
    def d20(self):
        print("Agilidade atual:", self.agilidadebase)
        print("rolando a agilidade 🎲 . . .")
        sleep(0.5)

        d20 = randint(self.agilidadebase, 20)

        print(d20)
        return d20
    def danotot (self,d10,d20) :
        danotot = d10
        if self.danobase > 0:
            print(f"+ {self.danobase} de bônus") 
            danotot += self.danobase
        if self.arma and self.arma.dano > 0:
            danotot += self.arma.dano
            print(f"+ {self.arma.dano} ⚔️")
        if d20 >=20:
            print("especial ativado!!!")
            sleep(0.3)
            danotot *= 2
        return danotot


    def adicionar_item_inventario(self,item):
        print(f"{item.nome} foi adicionado no inventario")
        self.inventario.append(item)
    def mostrar_inventario(self):
        if not self.inventario:
            print("Inventario vazio")
            return

        print("\n=== INVENTÁRIO ===")

        for item in self.inventario:

            # Equipamentos e poções
            if hasattr(item, "tipo"):
                print(
                    f"- {item.nome} | "
                    f"Tipo: {item.tipo} | "
                    f"Valor: {item.valor}"
                )

                if hasattr(item, "dano"):
                    print(f"  Dano: {item.dano}")

                if hasattr(item, "agilidade"):
                    print(f"  Agilidade: {item.agilidade}")

                if hasattr(item, "proteção"):
                    print(f"  Proteção: {item.proteção}")

                if hasattr(item, "cura"):
                    print(f"  Cura: {item.cura}")

            # Materiais
            else:
                print(
                    f"- {item.nome} | "
                    f"Material | "
                    f"Valor: {item.valor}"
                )
                print(f"  Descrição: {item.descricao}")

        if self.arma:
            print(f"Arma equipada: {self.arma.nome}")

        if self.anel:
            print(f"Anel equipado: {self.anel.nome}")

        if self.armadura:
            print(f"Armadura equipada: {self.armadura.nome}")
    def equipar(self,item):
        if item not in self.inventario :
            print(f"{item.nome} não esta no inventario")
            return
        if item.tipo == 'arma' :
            if self.arma :
                print(f"desequipando {self.arma.nome}")
            self.arma = item
        elif item.tipo == 'anel' : 
            if self.anel:
                print(f"desequipando {self.anel.nome}")
            self.anel = item
            self.agilidadebase = self.anel.agilidade
        print(f"{self.nome} equipou {item.nome}")
        if item.tipo == 'armadura' :
            if self.armadura:
                print(f"desequipando {self.armadura.nome}")
            self.armadura = item
            self.proteção = self.armadura.proteção
    def usar_pocao(self):
        pocoes = [
            item for item in self.inventario
            if item.tipo == "poção"
        ]

        if not pocoes:
            print("Você não possui poções!")
            return

        print("\n=== SUAS POÇÕES ===")

        for i, pocao in enumerate(pocoes):
            print(f"[{i}] {pocao.nome} | Cura: {pocao.cura}")

        try:
            escolha = int(input("Qual poção deseja usar? "))

            if escolha < 0 or escolha >= len(pocoes):
                print("Opção inválida!")
                return

            pocao = pocoes[escolha]

            cura_real = min(pocao.cura, self.hp_maximo - self.hp)
            self.hp += cura_real
            self.inventario.remove(pocao)

            print(f"{self.nome} recuperou {cura_real} HP!")
            print(f"HP: {self.hp}")

        except ValueError:
            print("Digite um número válido!")
    def adicionar_criatura_capturada(self, criatura):
        self.criaturas_capturadas.append(criatura)
        print(f"{criatura.nome} foi capturado!")
    def mostrar_criaturas_capturadas(self):
        print("\n=== CRIATURAS CAPTURADAS ===")

        if not self.criaturas_capturadas:
            print("Você ainda não capturou nenhuma criatura!")
            return

        for i, criatura in enumerate(self.criaturas_capturadas):
            print(f"[{i}] {criatura.nome} | HP: {criatura.hp}")

        try:
            escolha = int(input("Qual criatura deseja usar? "))

            if escolha < 0 or escolha >= len(self.criaturas_capturadas):
                print("Opção inválida!")
                return

            self.criatura_ativa = self.criaturas_capturadas[escolha]
            print(f"{self.criatura_ativa.nome} foi escolhida para a batalha!")

        except ValueError:
            print("Digite um número válido!")