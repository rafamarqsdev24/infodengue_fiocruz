import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap


def plotar_nulos(
    df: pd.DataFrame, nome_coluna: str, tipo: str, cor: str,
    titulo: str = "", rotulo: str = "", formato_rotulo: str = "%.1f%%",
) -> plt.Axes:
    """Recebe um DataFrame e retorna a área de plotagem com um gráfico.
    Args:
        df: DataFrame fonte para o gráfico
        nome_coluna: coluna a ser plotada e ordenada
        tipo: tipo de gráfico ("barh" ou "bar")
        cor: cor das barras
        titulo: título do gráfico
        rotulo: rótulo do eixo dos valores
        formato_rotulo: formato do valor escrito na barra
    Returns:
        plt.Axes: Área de plotagem"""
    
    dados = df[nome_coluna].sort_values()

    ax = dados.plot(
        kind=tipo,
        figsize=(8, 0.4 * len(dados) + 1.5),
        color=cor,
        edgecolor="white",
    )

    ax.bar_label(ax.containers[0], fmt=formato_rotulo, padding=3)
    ax.set_title(titulo, loc="left")
    ax.set_axisbelow(True)
    ax.grid(axis="x" if tipo == "barh" else "y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)

    if tipo == "barh":
        ax.set_xlabel(rotulo)
        ax.set_ylabel("")
    else:
        ax.set_ylabel(rotulo)
        ax.set_xlabel("")

    plt.tight_layout()
    return ax


def plotar_falhas_clima(sem_dado: pd.Series, total: int) -> plt.Axes:
    """Uma barra por falha: quantas semanas durou e quantas atingiram todos os municípios.
    Args:
        sem_dado: municípios sem dado em cada semana (índice = data, 0 se não há falha)
        total: número total de municípios
    Returns:
        plt.Axes: Área de plotagem"""

    falhas = sem_dado[sem_dado > 0]
    datas = falhas.index.to_series()
    numero = (datas.diff() != pd.Timedelta(weeks=1)).cumsum()  # semanas seguidas = mesma falha

    tabela = pd.DataFrame(
        {
            "todos": (falhas == total).groupby(numero).sum(),
            "alguns": (falhas < total).groupby(numero).sum(),
        }
    )
    tabela.index = [f"{inicio:%d/%m/%Y}" for inicio in datas.groupby(numero).min()]

    parcial = falhas[falhas < total]
    ax = tabela.plot(
        kind="barh", stacked=True, color=["#c0392b", "#e08e0b"],
        figsize=(8, 0.5 * len(tabela) + 1.5), edgecolor="white",
    )
    ax.invert_yaxis()
    for i, soma in enumerate(tabela.sum(axis=1)):
        ax.text(soma + 0.2, i, f"{soma} sem.", va="center")

    ax.set_xlim(0, tabela.sum(axis=1).max() * 1.15)
    ax.set_title("Falhas nos dados de clima", loc="left")
    ax.set_xlabel("Semanas sem dado")
    ax.set_ylabel("Início da falha")
    ax.legend(
        [f"todos os {total} municípios", f"só alguns (de {parcial.min()} a {parcial.max()})"],
        frameon=False, loc="lower right",
    )
    ax.set_axisbelow(True)
    ax.grid(axis="x", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    return ax

def plotar_linha_por_ano(
    serie: pd.Series, anos: range, titulo: str = "", rotulo: str = "", formato_rotulo: str = "%d"
) -> plt.Axes:
    """Gráfico de linhas com um valor por ano.
    Args:
        serie: valores com o ano no índice
        anos: todos os anos a mostrar (os que faltam na série entram com 0)
        titulo: título do gráfico
        rotulo: rótulo do eixo dos valores
        formato_rotulo: formato do valor escrito em cada ponto
    Returns:
        plt.Axes: Área de plotagem"""

    dados = serie.reindex(anos, fill_value=0)
    ax = dados.plot(marker="o", figsize=(10, 3))

    for ano, valor in dados.items():
        if valor > 0: 
            ax.annotate(formato_rotulo % valor, (ano, valor), textcoords="offset points",
                        xytext=(0, 6), ha="center")

    ax.margins(y=0.15)
    ax.set_title(titulo, loc="left")
    ax.set_xlabel("")
    ax.set_ylabel(rotulo)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    return ax


def plotar_boxplot(df, coluna, por, titulo, rotulo, cor="#4C72B0"):
    """Plota um gráfico de BloxPot para verificar os Outliers
    Args:
        df: DataFrame com os dados
        coluna: nome da coluna a ser plotada
        por: nome da coluna para agrupar os dados
        titulo: título do gráfico
        rotulo: rótulo do eixo dos valores
        cor: cor do boxplot
    Returns:
        plt.Axes: Área de plotagem
    """

    ordem = df.groupby(por)[coluna].median().sort_values().index
    dados = [df.loc[df[por] == item, coluna] for item in ordem]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.boxplot(dados, patch_artist=True, boxprops={"facecolor": cor, "alpha": 0.6},
               flierprops={"markersize": 3})
    ax.set_xticks(range(1, len(ordem) + 1))
    ax.set_xticklabels(ordem, rotation=45, ha="right")
    ax.set_title(titulo)
    ax.set_ylabel(rotulo)
    plt.tight_layout()

    return ax

def plotar_dispersao(df, x, y, destaque, rotulo_destaque, titulo, rotulo_x, rotulo_y,
                     cor="#4C72B0", cor_destaque="#C44E52"):
    """Plota um gráfico de Dispersão para visualizar a relação entre duas variáveis
    Args:
        df: DataFrame com os dados
        x: nome da coluna do eixo x
        y: nome da coluna do eixo y
        destaque: série booleana para destacar pontos
        rotulo_destaque: rótulo para os pontos destacados
        titulo: título do gráfico
        rotulo_x: rótulo do eixo x
        rotulo_y: rótulo do eixo y
        cor: cor do scatter plot
        cor_destaque: cor dos pontos destacados
    Returns:
        plt.Axes: Área de plotagem
    """
    
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(df.loc[~destaque, x], df.loc[~destaque, y], s=8, alpha=0.4,
               color=cor, label="Demais municípios")
    ax.scatter(df.loc[destaque, x], df.loc[destaque, y], s=8, alpha=0.6,
               color=cor_destaque, label=rotulo_destaque)
    ax.set_title(titulo)
    ax.set_xlabel(rotulo_x)
    ax.set_ylabel(rotulo_y)
    ax.legend()
    plt.tight_layout()

    return ax
