import random
secret=random.randint(1,100); tries=0
print("Adivinhe um número entre 1 e 100.")
while True:
 try: n=int(input("Palpite: "))
 except ValueError: print("Digite um inteiro."); continue
 tries+=1
 if n==secret: print(f"Acertou em {tries} tentativas!"); break
 print("Maior!" if n<secret else "Menor!")
