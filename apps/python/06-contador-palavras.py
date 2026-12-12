# Analisa texto informado no terminal
texto=input("Cole ou digite um texto: ")
palavras=texto.split()
print("Caracteres:",len(texto))
print("Palavras:",len(palavras))
print("Linhas:",len(texto.splitlines()) or (1 if texto else 0))
print("Média de letras por palavra:",round(sum(map(len,palavras))/len(palavras),2) if palavras else 0)
