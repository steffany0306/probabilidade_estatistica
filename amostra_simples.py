import pandas as pd

df = pd.read_csv("netflix_titles.csv")

print(df.columns)

filmes = df[df['type'] == 'Movie']

amostra = filmes.sample(n=100, random_state=42)

print(amostra[['title', 'country', 'release_year', 'rating']].head())

amostra.to_csv("amostra_100_filmes.csv", index=False)

print("Amostra criada")