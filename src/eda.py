from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# =====================================
# CONFIGURAÇÃO
# =====================================

BASE_DIR = Path(__file__).resolve().parent

DATASET = BASE_DIR / "datasets" / "infracoes_tratado.csv"

OUTPUTS_DIR = BASE_DIR / "outputs"
CHARTS_DIR = OUTPUTS_DIR / "charts"
TABLES_DIR = OUTPUTS_DIR / "tables"

CHARTS_DIR.mkdir(parents=True, exist_ok=True)
TABLES_DIR.mkdir(parents=True, exist_ok=True)


# =====================================
# FUNÇÕES AUXILIARES
# =====================================

def salvar_grafico(nome_arquivo):
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / nome_arquivo)
    plt.close()


def salvar_tabela(serie, nome_arquivo):
    serie.to_csv(TABLES_DIR / nome_arquivo)


# =====================================
# CARREGAMENTO
# =====================================

print("Carregando dataset...")

df = pd.read_csv(
    DATASET,
    low_memory=False
)

print("Dataset carregado com sucesso!")


# =====================================
# VISÃO GERAL
# =====================================

print("\n" + "=" * 60)
print("VISÃO GERAL")
print("=" * 60)

print(f"Registros: {len(df):,}")
print(f"Colunas: {len(df.columns)}")

print("\nTipos de dados:")
print(df.dtypes)

print("\nValores nulos:")
print(df.isnull().sum())

print("\nDuplicados:")
print(df.duplicated().sum())


# =====================================
# CARDINALIDADE
# =====================================

print("\n" + "=" * 60)
print("CARDINALIDADE")
print("=" * 60)

print(f"UFs: {df['uf'].nunique()}")
print(f"Municípios: {df['municipio'].nunique()}")
print(f"Marcas: {df['marca'].nunique()}")
print(f"Espécies: {df['especie'].nunique()}")
print(f"Infrações: {df['infracao'].nunique()}")


# =====================================
# ESTATÍSTICAS NUMÉRICAS
# =====================================

print("\n" + "=" * 60)
print("ESTATÍSTICAS NUMÉRICAS")
print("=" * 60)

print(df.describe())


# =====================================
# TOP INFRAÇÕES
# =====================================

print("\nGerando análise de infrações...")

top_infracoes = (
    df["infracao"]
    .value_counts()
    .head(20)
)

print(top_infracoes)

salvar_tabela(
    top_infracoes,
    "top_infracoes.csv"
)

top_infracoes.sort_values().plot(
    kind="barh"
)

plt.title("20 Infrações Mais Frequentes")

salvar_grafico(
    "top_infracoes.png"
)


# =====================================
# TOP UFs
# =====================================

print("\nGerando análise por UF...")

top_ufs = (
    df["uf"]
    .value_counts()
)

print(top_ufs.head(20))

salvar_tabela(
    top_ufs,
    "top_ufs.csv"
)

top_ufs.head(15).plot(
    kind="bar"
)

plt.title("Top 15 UFs com Mais Infrações")

salvar_grafico(
    "top_ufs.png"
)


# =====================================
# TOP MUNICÍPIOS
# =====================================

print("\nGerando análise de municípios...")

top_municipios = (
    df["municipio"]
    .value_counts()
    .head(20)
)

print(top_municipios)

salvar_tabela(
    top_municipios,
    "top_municipios.csv"
)

top_municipios.sort_values().plot(
    kind="barh"
)

plt.title("20 Municípios com Mais Infrações")

salvar_grafico(
    "top_municipios.png"
)


# =====================================
# TOP MARCAS
# =====================================

print("\nGerando análise de marcas...")

top_marcas = (
    df["marca"]
    .value_counts()
    .head(20)
)

print(top_marcas)

salvar_tabela(
    top_marcas,
    "top_marcas.csv"
)

top_marcas.sort_values().plot(
    kind="barh"
)

plt.title("20 Marcas Mais Autuadas")

salvar_grafico(
    "top_marcas.png"
)


# =====================================
# ESPÉCIES DE VEÍCULO
# =====================================

print("\nGerando análise de espécies...")

top_especies = (
    df["especie"]
    .value_counts()
    .head(20)
)

print(top_especies)

salvar_tabela(
    top_especies,
    "top_especies.csv"
)

top_especies.sort_values().plot(
    kind="barh"
)

plt.title("20 Espécies de Veículos Mais Frequentes")

salvar_grafico(
    "top_especies.png"
)


# =====================================
# INFRAÇÕES POR MÊS
# =====================================

print("\nGerando análise temporal...")

infra_mes = (
    df["mes"]
    .value_counts()
    .sort_index()
)

print(infra_mes)

salvar_tabela(
    infra_mes,
    "infracoes_por_mes.csv"
)

infra_mes.plot(
    marker="o"
)

plt.title("Infrações por Mês")

salvar_grafico(
    "infracoes_por_mes.png"
)


# =====================================
# INFRAÇÕES POR PERÍODO
# =====================================

print("\nGerando análise por período...")

periodo = (
    df["periodo"]
    .value_counts()
)

print(periodo)

salvar_tabela(
    periodo,
    "infracoes_por_periodo.csv"
)

periodo.plot(
    kind="bar"
)

plt.title("Infrações por Período do Dia")

salvar_grafico(
    "infracoes_por_periodo.png"
)


# =====================================
# FINALIZAÇÃO
# =====================================

print("\n" + "=" * 60)
print("EDA FINALIZADA")
print("=" * 60)

print(f"Gráficos salvos em: {CHARTS_DIR}")
print(f"Tabelas salvas em: {TABLES_DIR}")