import requests

BASE_URL = "https://apisidra.ibge.gov.br/values"


def extrair_pib(uf_codigo: str = "42", anos: str = "2019,2020,2021") -> list[dict]:
    """Busca o PIB municipal (tabela 5938, variavel 37) de uma UF no SIDRA/IBGE."""
    url = f"{BASE_URL}/t/5938/n6/in n3 {uf_codigo}/v/37/p/{anos}"
    print(f"[extract] GET {url}")
    resposta = requests.get(url, timeout=60)
    resposta.raise_for_status()
    dados = resposta.json()
    print(f"[extract] {len(dados) - 1} registros recebidos")
    return dados
