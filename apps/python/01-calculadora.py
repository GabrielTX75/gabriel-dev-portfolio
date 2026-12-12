# Python 3 | Calculadora de terminal
def calc():
    print("Calculadora: + - * / (q para sair)")
    while True:
        op=input("Operação: ").strip()
        if op.lower()=="q": break
        try:
            a=float(input("Primeiro número: ")); b=float(input("Segundo número: "))
            if op=="+": r=a+b
            elif op=="-": r=a-b
            elif op=="*": r=a*b
            elif op=="/": r=a/b
            else: print("Operação inválida"); continue
            print("Resultado:",r)
        except ZeroDivisionError: print("Não é possível dividir por zero.")
        except ValueError: print("Digite números válidos.")
if __name__=="__main__": calc()
