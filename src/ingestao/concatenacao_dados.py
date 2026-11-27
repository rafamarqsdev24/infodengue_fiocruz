from pathlib import Path
import pandas as pd

TOTAL_MUNICIPIOS = 13

PASTA_RAIZ = Path(__file__).resolve().parents[2]
PASTA_RAW = PASTA_RAIZ / "data" / "raw"
PASTA_INTERIM = PASTA_RAIZ / "data" / "interim"


def concatenar_dados() -> None:
    """Une os CSVs de data/raw/ e salva o resultado em data/interim/."""
    arquivos = sorted(PASTA_RAW.glob("dengue_*.csv"))
    if len(arquivos) != TOTAL_MUNICIPIOS:
        raise ValueError(
            f"Esperava {TOTAL_MUNICIPIOS} arquivos, encontrei {len(arquivos)}."
        )

    dados = pd.concat((pd.read_csv(arquivo) for arquivo in arquivos), ignore_index=True)

    if dados.duplicated(["geocodigo", "SE"]).any():
        raise ValueError("Há semanas epidemiológicas duplicadas por município.")

    PASTA_INTERIM.mkdir(parents=True, exist_ok=True)
    destino = PASTA_INTERIM / "dengue_baixada.csv"
    dados.to_csv(destino, index=False)
    print(f"{len(dados)} linhas de {len(arquivos)} municípios -> {destino.name}")


if __name__ == "__main__":
    concatenar_dados()
