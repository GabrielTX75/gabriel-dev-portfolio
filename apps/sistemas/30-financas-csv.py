import csv
from pathlib import Path
f=Path("movimentos.csv")
if not f.exists(): f.write_text("tipo,descricao,valor\\n",encoding="utf-8")
while True:
 op=input("\\n1 adicionar 2 resumo 0 sair: ")
 if op=="0": break
 if op=="1":
  tipo=input("receita ou despesa: ").lower(); desc=input("Descrição: ")
  try:
   val=float(input("Valor: "))
   if tipo not in ("receita","despesa") or val<0: raise ValueError
   with f.open("a",newline="",encoding="utf-8") as a: csv.writer(a).writerow([tipo,desc,val])
  except ValueError: print("Dados inválidos")
 elif op=="2":
  rows=list(csv.DictReader(f.open(encoding="utf-8"))); inc=sum(float(x["valor"]) for x in rows if x["tipo"]=="receita"); out=sum(float(x["valor"]) for x in rows if x["tipo"]=="despesa"); print(f"Receitas {inc:.2f} | Despesas {out:.2f} | Saldo {inc-out:.2f}")
