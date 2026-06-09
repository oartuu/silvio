from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

ARQUIVO_ENTRADA = BASE_DIR / "datasets" / "infracoes_unificado.csv"
ARQUIVO_SAIDA = BASE_DIR / "datasets" / "infracoes_tratado.csv"


def padronizar_colunas(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.normalize("NFKD")
        .str.encode("ascii", errors="ignore")
        .str.decode("utf-8")
        .str.replace(" ", "_", regex=False)
        .str.replace("/", "_", regex=False)
        .str.replace("(", "", regex=False)
        .str.replace(")", "", regex=False)
    )

    return df


def main():
    print("Carregando dataset...")

    df = pd.read_csv(
        ARQUIVO_ENTRADA,
        low_memory=False
    )

    print(f"Registros originais: {len(df):,}")

    # -----------------------------------
    # Padronização de colunas
    # -----------------------------------

    df = padronizar_colunas(df)

    # -----------------------------------
    # Remover colunas sem utilidade
    # -----------------------------------

    colunas_remover = [
        "numero_do_auto",
        "assinatura_do_auto",
        "codigo_da_infracao",
        "enquadramento_da_infracao",
        "inicio_vigencia_da_infracao",
        "fim_vigencia_infracao"
    ]

    df = df.drop(
        columns=colunas_remover,
        errors="ignore"
    )

    # -----------------------------------
    # Renomear colunas importantes
    # -----------------------------------

    df = df.rename(columns={
        "data_da_infracao_dd_mm_aaaa": "data",
        "uf_infracao": "uf",
        "descricao_abreviada_infracao": "infracao",
        "descricao_marca_veiculo": "marca",
        "descricao_especie_veiculo": "especie",
        "hora_infracao": "hora"
    })

    # -----------------------------------
    # Tratar valores ausentes
    # -----------------------------------

    df["marca"] = df["marca"].fillna("NAO INFORMADO")
    df["especie"] = df["especie"].fillna("NAO INFORMADO")

    # -----------------------------------
    # Tratar valores inválidos
    # -----------------------------------

    df["marca"] = df["marca"].replace({
        "-1": "NAO INFORMADO"
    })

    df["especie"] = df["especie"].replace({
        "-1": "NAO INFORMADO"
    })

    # -----------------------------------
    # Padronizar textos
    # -----------------------------------

    colunas_texto = [
        "uf",
        "municipio",
        "marca",
        "especie",
        "infracao"
    ]

    for coluna in colunas_texto:
        df[coluna] = (
            df[coluna]
            .astype(str)
            .str.strip()
            .str.upper()
        )

    # -----------------------------------
    # Converter data
    # -----------------------------------

    df["data"] = pd.to_datetime(
        df["data"],
        dayfirst=True,
        errors="coerce"
    )

    # -----------------------------------
    # remover nulos
    # -----------------------------------

    print(f"Registros antes: {len(df):,}")

    df = df.dropna(subset=["data"])

    print(f"Registros depois: {len(df):,}")



    # -----------------------------------
    # Criar atributos temporais
    # -----------------------------------

    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month
    df["dia"] = df["data"].dt.day

    # -----------------------------------
    # Faixas de horário
    # -----------------------------------

    df["periodo"] = pd.cut(
        df["hora"],
        bins=[0, 6, 12, 18, 24],
        labels=[
            "MADRUGADA",
            "MANHA",
            "TARDE",
            "NOITE"
        ],
        include_lowest=True
    )

    # -----------------------------------
    # Remover duplicados
    # -----------------------------------

    antes = len(df)

    df = df.drop_duplicates()

    depois = len(df)

    print(f"Duplicados removidos: {antes - depois}")

    # -----------------------------------
    # Salvar dataset final
    # -----------------------------------

    df.to_csv(
        ARQUIVO_SAIDA,
        index=False
    )

    print(f"Dataset final: {len(df):,} registros")
    print(f"Arquivo salvo em: {ARQUIVO_SAIDA}")


if __name__ == "__main__":
    main()