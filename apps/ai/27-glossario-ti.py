gloss={"arquivo":"file","pasta":"folder","janela":"window","rede":"network","segurança":"security","banco de dados":"database","desenvolvedor":"developer","nuvem":"cloud"}
q=input("Termo em português: ").strip().lower(); print(gloss.get(q,"Termo ainda não cadastrado."))
