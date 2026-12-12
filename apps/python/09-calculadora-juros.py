# Simulador educativo de juros compostos (não é recomendação financeira)
p=float(input("Valor inicial: R$ ")); taxa=float(input("Taxa mensal (%): "))/100
meses=int(input("Meses: "))
if p<0 or meses<0: raise SystemExit("Valores não podem ser negativos.")
total=p*(1+taxa)**meses
print(f"Montante estimado: R$ {total:.2f}")
print(f"Rendimento: R$ {total-p:.2f}")
