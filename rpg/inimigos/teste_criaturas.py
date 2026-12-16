from monstros.mostros import monstros
from mistumons.mistumons import mistumons

goblin = monstros.gerar_monstro()
galhin = mistumons.gerar_mistumon()

print("\n=== TESTE DE COMBATE ===")

print(f"{goblin.nome}: {goblin.hp} HP")
goblin.receber_dano(10)

print(f"\n{galhin.nome}: {galhin.hp} HP")
galhin.receber_dano(5)

print("\n=== RESULTADO ===")
print("Goblin vivo:", goblin.esta_vivo())
print("MistuMon vivo:", galhin.esta_vivo())