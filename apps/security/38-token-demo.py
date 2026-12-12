# Token de demonstração para desenvolvimento local; nunca publique segredos.
import secrets
n=int(input("Bytes (16 a 32): "))
if not 16<=n<=32: raise SystemExit("Escolha entre 16 e 32.")
print(secrets.token_urlsafe(n))
