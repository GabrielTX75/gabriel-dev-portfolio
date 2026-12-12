# Gera senha aleatória local; não salva nem envia a senha.
import secrets,string
n=int(input("Tamanho (8 a 64): "))
if not 8<=n<=64: raise SystemExit("Escolha entre 8 e 64.")
chars=string.ascii_letters+string.digits+"!@#$%&*+-_"
print("Senha:", "".join(secrets.choice(chars) for _ in range(n)))
