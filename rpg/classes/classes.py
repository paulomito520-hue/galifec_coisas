class SistemaClasses:

    catalogo = {
        "mago": [
            "bola_de_fogo",
            "escudo_magico",
            "explosao_elemental"
        ],

        "cavaleiro": [
            "golpe_pesado",
            "defesa_reforcada",
            "contra_ataque"
        ],

        "arqueiro": [
            "tiro_preciso",
            "disparo_duplo",
            "flecha_perfurante"
        ],

        "treinador": [
            "fortalecer_mistumon",
            "recuperar_mistumon",
            "ataque_combinado"
        ],
        "domador": [
            "fortalecer_monstro",
            "recuperar_monostro",
            "ataque_combonado"
        ]
    }

    def __init__(self, classe_inicial):

        self.desbloqueadas = {
            classe_inicial: 1
        }

        self.ativa = classe_inicial

    def desbloquear(self, nome):

        if nome not in self.catalogo:
            print("Essa classe não existe!")
            return

        if nome in self.desbloqueadas:
            print("Você já desbloqueou essa classe!")
            return

        self.desbloqueadas[nome] = 1

        print(f"Nova classe desbloqueada: {nome}!")

    def ativar(self, nome):

        if nome not in self.desbloqueadas:
            print("Você ainda não desbloqueou essa classe!")
            return

        self.ativa = nome
        print(f"Classe ativa: {nome}")

    def mostrar_classes(self):

        print("\n=== SUAS CLASSES ===")

        for nome, nivel in self.desbloqueadas.items():

            ativa = " (ATIVA)" if nome == self.ativa else ""

            print(f"{nome} | Nível {nivel}{ativa}")
