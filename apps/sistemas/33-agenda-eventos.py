import csv
from pathlib import Path
f=Path("eventos.csv")
if not f.exists(): f.write_text("data,evento\\n",encoding="utf-8")
while True:
 op=input("\\n1 listar 2 adicionar 0 sair: ")
 if op=="0": break
 if op=="1":
  for r in csv.reader(f.open(encoding="utf-8")): print(" — ".join(r))
 elif op=="2":
  d=input("Data AAAA-MM-DD: "); e=input("Evento: ")
  if d and e:
   with f.open("a",newline="",encoding="utf-8") as a: csv.writer(a).writerow([d,e])
