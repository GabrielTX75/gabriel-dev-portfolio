import re
text=input("Cole um texto: ").strip(); sentences=re.split(r'(?<=[.!?])\\s+',text); words=re.findall(r'\\w+',text.lower()); freq={}
for w in words:
 if len(w)>3: freq[w]=freq.get(w,0)+1
ranked=sorted(enumerate(sentences),key=lambda x:sum(freq.get(w.lower(),0) for w in re.findall(r'\\w+',x[1])),reverse=True); n=max(1,min(5,len(sentences))); chosen={i for i,_ in ranked[:n]}
print("\\nResumo:\\n"+" ".join(s for i,s in enumerate(sentences) if i in chosen))
