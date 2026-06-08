import pandas as pd

print("carregando...")


df = pd.read_csv(
    "datasets/infracoes_unificado.csv",
    low_memory=False
)

print("Shape:")
print(df.shape)

print("\nColunas:")
print(df.columns.tolist())

print("\nTipos:")
print(df.dtypes)

print("\nValores nulos:")
print(df.isnull().sum())

