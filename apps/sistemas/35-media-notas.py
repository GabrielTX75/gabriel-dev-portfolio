grades=[]
while True:
 s=input("Nota de 0 a 10 (ou fim): ")
 if s.lower()=="fim": break
 try:
  n=float(s)
  if 0<=n<=10: grades.append(n)
  else: print("Use nota de 0 a 10.")
 except ValueError: print("Valor inválido.")
if grades: print(f"Média: {sum(grades)/len(grades):.2f}")
else: print("Nenhuma nota informada.")
