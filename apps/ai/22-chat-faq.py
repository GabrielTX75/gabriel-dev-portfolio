faq={"horário":"Atendimento em horário comercial.","preço":"Os preços dependem do serviço escolhido.","contato":"Use o canal oficial de contato.","ajuda":"Descreva sua dúvida com palavras-chave."}
print("FAQ local. Digite sair para encerrar.")
while True:
 q=input("Você: ").lower()
 if q=="sair": break
 hits=[(len(set(q.split())&set(k.split())),v) for k,v in faq.items()]
 best=max(hits,key=lambda x:x[0]); print("Bot:",best[1] if best[0] else "Não encontrei resposta. Reformule.")
