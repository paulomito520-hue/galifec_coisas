class material:
    def __init__(self, nome, valor=0, descricao=""):
        self.nome = nome
        self.valor = valor
        self.descricao = descricao
materiais_disponiveis = {
    "gel": material("Gel", 5, "Uma substância gelatinosa."),
    "pedra": material("Pedra", 3, "Uma pedra comum."),
    "galho": material("Galho", 2, "Um pedaço de madeira.")
}