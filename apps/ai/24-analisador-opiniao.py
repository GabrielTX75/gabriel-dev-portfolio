# Demonstração por palavras-chave, não é um modelo de IA.
pos={"ótimo","excelente","bom","gostei","incrível","feliz"}; neg={"ruim","péssimo","horrível","odiei","triste","terrível"}
s=input("Texto: ").lower(); words=set(s.split()); p=len(words&pos); n=len(words&neg)
print("Positivo" if p>n else "Negativo" if n>p else "Neutro/inconclusivo", "| sinais:",p,"positivos e",n,"negativos")
