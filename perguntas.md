Pergunta 1
Quais são as infrações mais registradas em cada estado brasileiro?

Objetivo:
Identificar padrões regionais de comportamento infracional.

Variáveis:

uf
descricao_abreviada_infracao

Técnicas:

Agrupamento
Ranking
Top N

Pergunta 2
Quais marcas de veículos estão mais associadas às infrações registradas?

Objetivo:
Verificar quais fabricantes aparecem com maior frequência nas autuações.

Variáveis:

marca_veiculo
descricao_abreviada_infracao

Técnicas:

Frequência
Ranking
Distribuição

Pergunta 3
Existe relação entre o tipo de infração e a categoria do veículo?

Objetivo:
Descobrir quais categorias cometem determinados tipos de infrações com maior frequência.

Variáveis:

categoria_veiculo
descricao_abreviada_infracao

Técnicas:

Tabela de contingência
Análise de associação
Heatmap

Exemplo de insight:

Ônibus → excesso de passageiros
Motocicletas → capacete irregular
Caminhões → excesso de peso

Pergunta 4
Em quais períodos do ano ocorrem mais infrações?

Objetivo:
Identificar sazonalidade ao longo de 2021.

Variáveis:

data_da_infracao

Técnicas:

Série temporal
Agrupamento por mês
Tendência

Mesmo tendo apenas 2021, ainda é uma análise temporal válida.

Exemplo:

Janeiro: 380 mil
Fevereiro: 420 mil
...
Dezembro: 510 mil

Pergunta 5
Quais estados apresentam o maior índice de infrações em relação à frota fiscalizada?

Objetivo:
Comparar intensidade das autuações entre estados.

Se houver alguma variável relacionada a veículos fiscalizados ou registros únicos.

Caso não exista:

Alternativa

Quais municípios concentram a maior quantidade de infrações dentro de cada estado?

Variáveis:

uf
municipio

Técnicas:

Agrupamento geográfico
Ranking
Pareto (80/20)