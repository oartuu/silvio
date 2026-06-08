from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

ARQUIVO = BASE_DIR / "datasets" / "infracoes_tratado.csv"


def main():
    print("Carregando dataset...")

    df = pd.read_csv(
        ARQUIVO,
        low_memory=False
    )

    print("\n" + "=" * 50)
    print("INFORMAÇÕES GERAIS")
    print("=" * 50)

    print(f"Linhas: {df.shape[0]:,}")
    print(f"Colunas: {df.shape[1]}")

    print("\nCOLUNAS:")
    for coluna in df.columns:
        print(f"- {coluna}")

    print("\n" + "=" * 50)
    print("TIPOS DE DADOS")
    print("=" * 50)

    print(df.dtypes)

    print("\n" + "=" * 50)
    print("VALORES NULOS")
    print("=" * 50)

    print(df.isnull().sum())

    print("\n" + "=" * 50)
    print("AMOSTRA")
    print("=" * 50)

    print(df.head())

    print("\n" + "=" * 50)
    print("DUPLICADOS")
    print("=" * 50)

    print(df.duplicated().sum())


if __name__ == "__main__":
    main()