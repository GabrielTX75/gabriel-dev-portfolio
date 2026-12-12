import sqlite3
db=sqlite3.connect("estoque.db"); db.execute("CREATE TABLE IF NOT EXISTS itens(id INTEGER PRIMARY KEY,nome TEXT UNIQUE,qtd INTEGER)")
while True:
 op=input("\\n1 listar 2 adicionar/atualizar 3 remover 0 sair: ")
 if op=="0": break
 if op=="1":
  for row in db.execute("SELECT * FROM itens"): print(row)
 elif op=="2":
  nome=input("Produto: ").strip()
  try:
   qtd=int(input("Quantidade: ")); db.execute("INSERT INTO itens(nome,qtd) VALUES(?,?) ON CONFLICT(nome) DO UPDATE SET qtd=excluded.qtd",(nome,qtd)); db.commit()
  except ValueError: print("Quantidade inválida")
 elif op=="3":
  try: db.execute("DELETE FROM itens WHERE id=?",(int(input("ID: ")),)); db.commit()
  except ValueError: print("ID inválido")
db.close()
