import pandas as pd

df = pd.read_csv("netflix_titles.csv")

filmes = df[df['type'] == 'Movie']

n = 500
n = min(n, len(filmes))  

proporcao = filmes['listed_in'].value_counts(normalize=True)

amostras = []

for genero, prop in proporcao.items():
    qtd = int(prop * n)  
    
    estrato = filmes[filmes['listed_in'] == genero]
    
    qtd = min(qtd, len(estrato)) 
    
   
    amostra_estrato = estrato.sample(n=qtd, random_state=42)
    
    amostras.append(amostra_estrato)

amostra_final = pd.concat(amostras)

if len(amostra_final) < n:
    restante = n - len(amostra_final)
    faltantes = filmes.drop(amostra_final.index).sample(n=restante)
    amostra_final = pd.concat([amostra_final, faltantes])

amostra_final.to_csv("amostra_extratificada_500.csv", index=False)

print("Amostra extratificada criada!")
print(f"Tamanho final: {len(amostra_final)}")