import pandas as pd


def calcular_df(
    df: pd.DataFrame, nome_coluna: str, agregacao: pd.Series
) -> pd.DataFrame:
    """
    Recebe o DataFrame bruto para calcular o o total e percentual agregado.
    Args:
        df: DataFrame bruto
        nome_coluna: coluna a ser agregada
        agregacao: cálculo a ser feito

    Returns:
        pd.DataFrame: retorna um novo DataFrame com uma coluna agregada e seu percentual
    """

    return pd.DataFrame(
        {
            nome_coluna: agregacao,
            "%": (agregacao / len(df) * 100).round(2),
        }
    ).sort_values(nome_coluna, ascending=False)


def resumo_colunas(df: pd.DataFrame) -> pd.DataFrame:
    """Tabela com tipo, nulos (n e %) e valores distintos de cada coluna."""
    resumo = pd.DataFrame(
        {
            "tipo": df.dtypes.astype(str),
            "nulos": df.isna().sum(),
            "pct_nulos": df.isna().mean().mul(100).round(1),
            "distintos": df.nunique(),
        }
    )
    return resumo.sort_values("pct_nulos", ascending=False)
