import re
s=input("Texto: "); s=re.sub(r'\\s+',' ',s).strip()
print("Texto limpo:",s); print("MAIÚSCULAS:",s.upper()); print("minúsculas:",s.lower())
