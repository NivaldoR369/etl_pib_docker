from pathlib import Path
import pandas as pd


def carregar(df: pd.DataFrame, destino: str = "dados/pib_sc.parquet") -> None:
    Path(destino).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(destino, index=False)
    print(f"[load] {len(df)} linhas gravadas em {destino}")
