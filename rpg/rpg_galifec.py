sairai = 0
from jogador.jogador import jogador
from equipamento.equipamentos import equipamento
from combat import combate
from partida.partida import partida
from loja.loja import loja
qj = int (input ("quantos jogadores teremos na partida?"))
hp = int(input("hp dos jogadores: "))
if qj < 2:
    print("São necessários pelo menos 2 jogadores!")
    exit()

jogadores = []

for i in range(qj):
    nome = input(f"Nome do jogador {i + 1}: ")
    jogadores.append(jogador(nome, hp))
for i in range (0, qj) :
    print(f"ola {jogadores[i].nome}")

minha_partida = partida(jogadores)
minha_partida.verificar_mortos()

jogadoratual = 0
nada_arma = equipamento("" , 0 ,0 , 0, "arma")
nada_anel = equipamento("" , 0 ,0 , 0, "anel")
turno = 0
minha_loja = loja()
minha_batalha = None
while True :
    minha_partida.verificar_mortos()

    if len(minha_partida.jogadores) <= 1:
        print("FIM DE JOGO!")

        if minha_partida.jogadores:
            print(f"Vencedor: {minha_partida.jogadores[0].nome}")
    

        break
    turno += 1
    minha_partida.lista_de_mortos()
    if len(minha_partida.jogadores) <= 1:
        print("FIM DE JOGO!")
        if minha_partida.jogadores:
            print(f"Vencedor: {minha_partida.jogadores[0].nome}")
        loja.turno = turno
        break
    print(f""" 
    vez do jogador {minha_partida.jogadores[jogadoratual].nome} HP: {minha_partida.jogadores[jogadoratual].hp} dinhero : {minha_partida.jogadores[jogadoratual].moedas}

    [1] atacar
    [2] loja
    [3] ver inventario
""")
    opc =  int(input ("sua opção : "))        
    if opc not in [1, 2, 3] :
        print("opção invalida!!!")
        opc =  int(input ("sua opção : "))  
    if opc == 1:
        jog = minha_partida.jogadores[jogadoratual]

        if minha_batalha is None:
            minha_batalha = combate(jog)
            minha_batalha.gerar_inimigos()
        

        minha_batalha.jog = jog
        minha_batalha.atacar()
        minha_partida.ganhar_moeda(
    jog=minha_partida.jogadores[jogadoratual],
    rodada=turno
)
    if opc == 2:
        minha_loja.entrar_loja(jog=minha_partida.jogadores[jogadoratual])
    if opc == 3 :

        jogadores[jogadoratual].mostrar_inventario()
        print("""
        [1] equipar item
        [2] desequipar item
        [3] sair
        [4] usar poção
        """)
        opcai = int (input ("sua opção : "))
        while sairai == 0 :
            if opcai not in [1, 2, 3, 4]:
                print("Opção inválida!")
                opcai = int(input("Sua opção: "))
            if opcai == 1 :
                eq_nome = input("Digite o nome do item que deseja equipar: ")

# procurar item no inventário
                item_encontrado = None
                for item in jogadores[jogadoratual].inventario:
                    if item.nome == eq_nome:
                        item_encontrado = item
                        break

                if item_encontrado:
                    jogadores[jogadoratual].equipar(item_encontrado)
                else:
                    print("Item não encontrado no inventário.")
                opcai = int (input ("sua opção : "))
                
            if opcai == 2 :
                print("""
        [1] desequipar arma
        [2] desequipar anel


    """)
                opcd = int (input ("sua opção : "))
                if opcd == 1 :
                    jogadores[jogadoratual].adicionar_item_inventario(nada_arma)
                    jogadores[jogadoratual].equipar(nada_arma)
                    print("""
        [1] equipar item
        [2] desequipar item
        [3] sair
        [4] usar poção
        """)
                    opcai = int (input ("sua opção : "))
                if opcd == 2 :
                    jogadores[jogadoratual].adicionar_item_inventario(nada_anel)
                    jogadores[jogadoratual].equipar(nada_anel)
                    print("""
        [1] equipar item
        [2] desequipar item
        [3] sair
        [4] usar poção
        """)
                    opcai = int (input ("sua opção : "))

            if opcai == 4 :
                jogadores[jogadoratual].usar_pocao()
                print("""
        [1] equipar item
        [2] desequipar item
        [3] sair
        [4] usar poção
        """)
                opcai = int(input ("sua opção : "))

            if opcai == 3 :
                sairai = 1
        sairai = 0
    jogadoratual = (jogadoratual + 1) % len(minha_partida.jogadores)

    if jogadoratual == 0 and minha_batalha is not None:
        minha_batalha.vez_inimigos(minha_partida.jogadores)
        minha_partida.verificar_mortos()
    if minha_batalha is not None:
        minha_batalha.inimigos_vivos()