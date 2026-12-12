import random
materia=input("Matéria: "); topics=[x.strip() for x in input("Tópicos separados por vírgula: ").split(",") if x.strip()]
if not topics: raise SystemExit("Informe ao menos um tópico.")
random.shuffle(topics); print("Plano de 50 minutos —",materia)
for i,t in enumerate(topics,1): print(f"{i}. {t}: {50//len(topics)} min")
print("Reserve 10 minutos para revisão e questões.")
