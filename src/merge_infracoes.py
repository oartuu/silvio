from pathlib import Path
import pandas as pd

PASTA_INFRACOES = Path("datasets/infracoes")

arquivos = sorted(PASTA_INFRACOES.glob("*.csv"))

dfs = []

print(PASTA_INFRACOES)
print(PASTA_INFRACOES.exists())
print(list(PASTA_INFRACOES.glob("*")))

for arquivo in arquivos:
    print(f"Lendo {arquivo.name}")

    df = pd.read_csv(
        arquivo,
        sep=";",
        encoding="latin1",
        low_memory=False
    )

    dfs.append(df)

df_infracoes = pd.concat(dfs, ignore_index=True)

print(f"Total de registros: {len(df_infracoes)}")

df_infracoes.to_csv(
    "datasets/infracoes_unificado.csv",
    index=False
)

print("Arquivo consolidado criado com sucesso.")