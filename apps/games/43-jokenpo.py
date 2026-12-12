import random
opts=["pedra","papel","tesoura"]
while True:
 u=input("pedra/papel/tesoura ou sair: ").lower()
 if u=="sair": break
 if u not in opts: print("Opção inválida"); continue
 c=random.choice(opts); print("Computador:",c)
 print("Empate!" if u==c else "Você venceu!" if (u,c) in [("pedra","tesoura"),("papel","pedra"),("tesoura","papel")] else "Computador venceu!")
