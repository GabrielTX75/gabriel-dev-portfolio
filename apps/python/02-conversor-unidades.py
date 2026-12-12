# Conversor de temperatura, distância e massa
def run():
    while True:
        print("\n1 Celsius/Fahrenheit  2 km/milhas  3 kg/libras  0 sair")
        op=input("> ")
        if op=="0": return
        try:
            v=float(input("Valor: "))
            if op=="1": print(f"{v} °C = {v*9/5+32:.2f} °F")
            elif op=="2": print(f"{v} km = {v*0.621371:.3f} milhas")
            elif op=="3": print(f"{v} kg = {v*2.20462:.3f} libras")
            else: print("Opção inválida")
        except ValueError: print("Valor inválido")
if __name__=="__main__": run()
