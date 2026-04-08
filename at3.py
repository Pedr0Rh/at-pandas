import pandas as pd

df = pd.read_csv("livros.csv", sep=";")

df.head()

df.info()
df.describe()

df.isnull().sum()

df[df["paginas"] == 0]

df["ano"].value_counts().sort_index()

def classificar_paginas(p):
    if p < 150:
        return "Curto"
    elif p <= 350:
        return "Médio"
    else:
        return "Longo"

df["faixa_paginas"] = df["paginas"].apply(classificar_paginas)

df_limpo = df[df["paginas"] > 0].copy()

mediana = df_limpo["ano"].median()
df_limpo["ano"] = df_limpo["ano"].fillna(mediana).astype(int)

df_limpo["decada"] = (df_limpo["ano"] // 10) * 10

df_limpo.groupby("decada")["paginas"].mean().sort_index()

df_limpo["autor"].value_counts().head(10)