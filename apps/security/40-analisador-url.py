from urllib.parse import urlparse
u=input("URL para análise (não será acessada): ").strip(); p=urlparse(u if "://" in u else "https://"+u)
checks=[("HTTPS",p.scheme=="https"),("Domínio presente",bool(p.hostname)),("Credenciais embutidas",bool(p.username or p.password))]
for label,value in checks: print(("OK" if value else "ATENÇÃO"),label)
print("Host:",p.hostname or "não identificado")
print("Aviso: análise superficial; HTTPS não garante que um site seja confiável.")
