# Quiz de conhecimentos gerais com pontuação
questions=[("Qual linguagem é conhecida por sua sintaxe simples?",["Python","C","Assembly"],0),("HTML define a estrutura de quê?",["Páginas web","Banco elétrico","Sistema operacional"],0),("Quanto é 9 x 7?",["56","63","72"],1)]
score=0
for q,opts,correct in questions:
    print("\n"+q)
    for i,o in enumerate(opts,1): print(i,o)
    try: ans=int(input("Resposta: "))-1
    except ValueError: ans=-1
    if ans==correct: print("Correto!"); score+=1
    else: print("Resposta:",opts[correct])
print(f"Resultado: {score}/{len(questions)}")
