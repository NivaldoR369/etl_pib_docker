import os
from .extract import extrair_pib
from .transform import transformar
from .load import carregar


def main() -> None:
    uf = os.getenv("UF_CODIGO", "42")  # 42 = Santa Catarina
    anos = os.getenv("ANOS", "2019,2020,2021")
    bruto = extrair_pib(uf, anos)
    limpo = transformar(bruto)
    carregar(limpo)


if __name__ == "__main__":
    main()
