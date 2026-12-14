import pandas as pd


def transformar(dados: list[dict]) -> pd.DataFrame:
    """A 1a linha da API e o cabecalho: usamos ela para nomear as colunas."""
    df = pd.DataFrame(dados)
    cabecalho = df.iloc[0].to_dict()
    df = df.iloc[1:].rename(columns=cabecalho).reset_index(drop=True)

    renomear = {
        "Município (Código)": "cod_municipio",
        "Município": "municipio",
        "Ano": "ano",
        "Variável": "variavel",
        "Unidade de Medida": "unidade",
        "Valor": "valor",
    }
    df = df[[c for c in renomear if c in df.columns]].rename(columns=renomear)

    df["ano"] = df["ano"].astype(int)
    # "-", "..." e "X" viram nulos, sem inventar valores
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    # validacoes basicas
    assert not df.empty, "DataFrame vazio"
    dup = df.duplicated(["cod_municipio", "ano"]).sum()
    assert dup == 0, f"{dup} duplicatas (municipio, ano)"
    print(f"[transform] {df.shape[0]} linhas, {df['valor'].isna().sum()} valores nulos")
    return df
