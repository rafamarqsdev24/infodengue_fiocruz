"""Baixa dados do IBGE e do InfoDengue para a Baixada Fluminense."""

from datetime import date
from io import StringIO
from pathlib import Path
import time

import pandas as pd
import requests

NOMES_BAIXADA = (
    "Belford Roxo", "Duque de Caxias", "Guapimirim", "Itaguaí", "Japeri", "Magé", "Mesquita", 
    "Nilópolis", "Nova Iguaçu", "Paracambi", "Queimados", "São João de Meriti", "Seropédica",
)

TENTATIVAS = 3
COLUNAS_IDENTIFICACAO = ["geocodigo", "SE", "municipio_nome", "data_iniSE"]
PASTA_RAW = Path(__file__).resolve().parents[2] / "data" / "raw"


def buscar_municipios_baixada() -> dict[int, str]:
    """Retorna {codigo_ibge: nome} dos municípios da Baixada."""
    resposta = requests.get(
        url="https://servicodados.ibge.gov.br/api/v1/localidades/estados/33/municipios",
        timeout=30,
    )
    resposta.raise_for_status()

    baixada = {
        m["id"]: m["nome"] for m in resposta.json() if m["nome"] in NOMES_BAIXADA
    }
    faltantes = sorted(set(NOMES_BAIXADA) - set(baixada.values()))

    if faltantes:
        raise ValueError(f"Municípios não encontrados no IBGE: {faltantes}")

    return baixada


def baixar_dados_municipio(codigo_ibge: int) -> pd.DataFrame:
    """Baixa os dados de dengue de um município, com até 3 tentativas."""
    parametros = {
        "disease": "dengue", "format": "csv", "ew_start": 1, "ew_end": 53, 
        "ey_start": 2010, "ey_end": date.today().year, "geocode": codigo_ibge,
    }

    for tentativa in range(1, TENTATIVAS + 1):
        try:
            resposta = requests.get(
                url="https://info.dengue.mat.br/api/alertcity",
                params=parametros,
                timeout=60,
            )
            resposta.raise_for_status()
            break

        except requests.RequestException:
            if tentativa == TENTATIVAS:
                raise

            time.sleep(2 * tentativa)

    resposta.encoding = "utf-8"
    tabela = pd.read_csv(StringIO(resposta.text))

    if tabela.empty:
        raise ValueError("A API retornou uma tabela vazia.")

    tabela["geocodigo"] = codigo_ibge

    return tabela[COLUNAS_IDENTIFICACAO + [c for c in tabela.columns if c not in COLUNAS_IDENTIFICACAO]]


def executar_extracao() -> None:
    """Baixa os municípios e salva um CSV por município em data/raw/."""
    PASTA_RAW.mkdir(parents=True, exist_ok=True)
    municipios = buscar_municipios_baixada()
    falhas = []

    for codigo, nome in municipios.items():
        try:
            tabela = baixar_dados_municipio(codigo)

        except (requests.RequestException, ValueError) as erro:
            falhas.append((nome, erro))

        else:
            arquivo = PASTA_RAW / f"dengue_{codigo}.csv"
            tabela.to_csv(arquivo, index=False)
            print(f"[ok] {nome}: {len(tabela)} linhas -> {arquivo.name}")

        time.sleep(1)

    if falhas:
        print(f"Extração concluída com {len(falhas)} falha(s):")

        for nome, erro in falhas:
            print(f"- {nome}: {erro}")

    else:
        print(f"Extração concluída para os {len(NOMES_BAIXADA)} municípios.")


if __name__ == "__main__":
    executar_extracao()