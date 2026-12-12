from random import randint
from time import sleep
from equipamento.equipamentos import equipamento

class jogador:
    def __init__(self,nome,hp):
        self.nome = nome
        self.hp = hp
        self.danobase = 0
        self.agilidadebase = 0
        self.inventario = []
        self.moedas = 4
        self.proteção = 0
        self.pocoes = 0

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
    def d20 (self) :
        print("rolando o agilidade 🎲 . . .")
        sleep(0.5)
        d20 = randint(1, 20)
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
        if not self.inventario :
            print("inventario vazio")
            return
        for item in self.inventario:
            print(f"- {item.nome} - dano : {item.dano}, agilidade : {item.agilidade}, valor : {item.valor}, tipo : {item.tipo}")

        if self.arma :
            print(f"arma equipada : {self.arma.nome}")
        if self.anel :
            print(f"anel equipado : {self.anel.nome}")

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
        print(f"{self.nome} equipou {item.nome}")
        if item.tipo == 'armadura' :
            if self.armadura:
                print(f"desequipando {self.armadura.nome}")
            self.armadura = item
            self.proteção = self.armadura.proteção
    def usar_pocao(self):
        if self.pocoes <= 0:
            print("Você não possui poções!")
            return

        cura = 20
        self.hp += cura
        self.pocoes -= 1

        print(f"{self.nome} recuperou {cura} HP!")