import random
word=random.choice(["python","algoritmo","teclado","internet","variavel"]); found=set(); tries=6
while tries:
 print(" ".join(c if c in found else "_" for c in word),"| tentativas:",tries)
 if all(c in found for c in word): print("Você venceu!"); break
 c=input("Letra: ").lower()[:1]
 if c in word: found.add(c)
 else: tries-=1
else: print("Fim de jogo. Palavra:",word)
