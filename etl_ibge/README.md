# etl_ibge

ETL em Python + Docker: PIB dos municipios de SC (IBGE/SIDRA, tabela 5938) em Parquet.

## Como rodar
    docker build -t etl-ibge:1.0 .
    docker run --rm --user $(id -u):$(id -g) -v "$PWD/dados:/app/dados" etl-ibge:1.0

## Variaveis opcionais
    -e UF_CODIGO=42 -e ANOS=2020,2021
