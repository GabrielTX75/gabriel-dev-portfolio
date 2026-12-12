# Cronômetro simples de terminal
import time
input("Enter para iniciar...")
inicio=time.monotonic()
input("Cronometrando... Enter para parar.")
decorrido=time.monotonic()-inicio
m,s=divmod(decorrido,60)
print(f"Tempo: {int(m):02d}:{s:05.2f}")
