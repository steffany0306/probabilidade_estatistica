import pandas as pd
import random

df = pd.read_csv("netflix_titles.csv")

N = len(df)

n = 1000

k = N // n

print(f"Tamanho total (N): {N}")
print(f"Tamanho da amostra (n): {n}")
print(f"Intervalo (k): {k}")

inicio = random.randint(0, k-1)
print(f"Início sorteado: {inicio}")

indices = list(range(inicio, N, k))

indices = indices[:n]

amostra = df.iloc[indices]

amostra.to_csv("amostra_sistematica_1000.csv", index=False)

print("Amostra sistemática criada com sucesso!")