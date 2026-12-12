# Consulta feriados nacionais via BrasilAPI; requer internet.
import json,urllib.request
y=input("Ano (ex. 2026): ")
if not y.isdigit() or len(y)!=4: raise SystemExit("Ano inválido.")
try:
 with urllib.request.urlopen(f"https://brasilapi.com.br/api/feriados/v1/{y}",timeout=10) as r: data=json.load(r)
 for h in data: print(h["date"],"-",h["name"])
except Exception as e: print("Falha na consulta:",e)
