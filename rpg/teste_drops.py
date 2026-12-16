from materiais.drops import drops

tabela = {
    "gel": 1.0,
    "pedra": 1.0,
    "galho": 1.0
}

itens = drops.gerar_drops(tabela)

print("Quantidade:", len(itens))

for item in itens:
    print(item.nome)