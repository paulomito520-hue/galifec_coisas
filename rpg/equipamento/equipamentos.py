
from random import choice, choices

class equipamento:
    qualidade = {
        "comum": 1,
        "raro": 1.75,
        "épico": 2.25,
        "lendario": 3,
        "mitico": 4
    }
    def __init__(self, nome, dano=0, proteção=0, cura=0, valor=0, agilidade=0, tipo=None, raridade=None):
        self.nome = nome
        self.dano = dano
        self.valor = valor
        self.agilidade = agilidade
        self.tipo = tipo
        self.raridade = raridade
        self.proteção = proteção
        self.cura = cura

    @classmethod
    def gerar_arma(cls, turno=5):
        dano_base = 3
        nomes_armas = ["espada", "foice", "faca", "machado", "adaga", "katana"]
        pesos = [70, 20, 7.5, 2, 0.5]

        nome_arma = choice(nomes_armas)
        raridade = choices(
            list(cls.qualidade.keys()),
            weights=pesos,
            k=1
        )[0]

        multiplicador = cls.qualidade[raridade]

        dano = int(multiplicador * dano_base * turno)
        valor = int(dano * 0.7)
        return cls(
            nome=nome_arma,
            dano=dano,
            valor=valor,
            agilidade=0,
            tipo="arma",
            raridade=raridade
        )
    @classmethod
    def gerar_armadura(cls, turno = 5):
        proteção_base = 10
        nomes_armaduras = ["colete de couro", "armadura de ferro", "armadura de cobre"]
        pesos = [70, 20, 7.5, 2, 0.5]

        nome_armadura = choice(nomes_armaduras)

        raridade = choices(
            list(cls.qualidade.keys()),
            weights=pesos,
            k=1
        )[0]

        multiplicador = cls.qualidade[raridade]

        proteção = int(multiplicador * proteção_base * turno)
        valor = int(proteção * 0.7)
        return cls(
            nome=nome_armadura,
            proteção=proteção,
            valor=valor,
            agilidade=0,
            tipo="armadura",
            raridade=raridade
        )
    @classmethod
    def gerar_poção_de_cura(cls, turno = 5):
        cura_base = 20
        nomes_poções = ["poção de cura"]
        pesos = [70, 20, 7.5, 2, 0.5]

        nome_poção = "poção de cura"

        raridade = choices(
            list(cls.qualidade.keys()),
            weights=pesos,
            k=1
        )[0]

        multiplicador = cls.qualidade[raridade]

        cura = int(multiplicador * cura_base * turno)
        valor = int(cura * 0.2)
        return cls(
            nome=nome_poção,
            cura=cura,
            valor=valor,
            agilidade=0,
            tipo="poção",
            raridade=raridade
        )
    @classmethod
    def gerar_veneno(cls, turno = 5):
        dano_base = 1
        nomes_poções = ["veneno"]
        pesos = [70, 20, 7.5, 2, 0.5]

        nome_poção = choice(nomes_poções)

        raridade = choices(
            list(cls.qualidade.keys()),
            weights=pesos,
            k=1
        )[0]

        multiplicador = cls.qualidade[raridade]

        dano = int(multiplicador * dano_base * turno)
        valor = int(dano * 0.7)
        return cls(
            nome=nome_poção,
            dano=dano,
            valor=valor,
            agilidade=0,
            tipo="poção",
            raridade=raridade
        )
    @classmethod
    def gerar_anel(cls, turno = 5):
        agilidade_base = 3
        nomes_anel = ["anel de força", "anel de agilidade"]
        pesos = [70, 20, 7.5, 2, 0.5]

        nome_anel = choice(nomes_anel)

        raridade = choices(
            list(cls.qualidade.keys()),
            weights=pesos,
            k=1
        )[0]

        multiplicador = cls.qualidade[raridade]

        agilidade = int(multiplicador * agilidade_base * turno)
        valor = int(agilidade * 0.7)
        return cls(
            nome=nome_anel,
            agilidade=agilidade,
            valor=valor,
            tipo="anel",
            raridade=raridade
        )