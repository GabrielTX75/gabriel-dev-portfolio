import json
from pathlib import Path
f=Path("pedidos.json"); data=json.loads(f.read_text()) if f.exists() else []
while True:
 op=input("\\n1 listar 2 novo 3 mudar status 0 sair: ")
 if op=="0": break
 if op=="1":
  for x in data: print(x)
 elif op=="2":
  cliente=input("Cliente: "); item=input("Produto/serviço: ")
  if cliente and item: data.append({"id":len(data)+1,"cliente":cliente,"item":item,"status":"Recebido"}); f.write_text(json.dumps(data,ensure_ascii=False,indent=2))
 elif op=="3":
  try:
   i=int(input("ID: ")); data[i-1]["status"]=input("Novo status: "); f.write_text(json.dumps(data,ensure_ascii=False,indent=2))
  except (ValueError,IndexError): print("Pedido não encontrado")
