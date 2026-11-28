import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]


def plotar_histograma(
    serie: pd.Series, titulo: str = "", rotulo: str = "", cor: str = "#4C72B0", bins: int = 60
) -> plt.Axes:
    """Histograma com a mediana e a média marcadas, cortado no percentil 99.
    Args:
        serie: valores a plotar
        titulo: título do gráfico
        rotulo: rótulo do eixo dos valores
        cor: cor das barras
        bins: quantidade de barras
    Returns:
        plt.Axes: Área de plotagem"""

    limite = serie.quantile(0.99)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(serie[serie <= limite], bins=bins, color=cor, edgecolor="white")
    ax.axvline(serie.median(), color="#C44E52", linestyle="--", label=f"Mediana: {serie.median():.1f}")
    ax.axvline(serie.mean(), color="#DD8452", linestyle="--", label=f"Média: {serie.mean():.1f}")

    ax.set_title(titulo, loc="left")
    ax.set_xlabel(rotulo)
    ax.set_ylabel("Semanas")
    ax.legend(frameon=False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    return ax


def plotar_perfil_mensal(tabela: pd.DataFrame, destaques: list) -> plt.Axes:
    """Três painéis com um valor por mês: % dos casos, temperatura e umidade.
    Args:
        tabela: índice = mês (1 a 12) e colunas `pct_casos`, `tempmed` e `umidmed`
        destaques: meses a pintar de vermelho nas barras
    Returns:
        plt.Axes: Área de plotagem do painel de cima"""

    fig, eixos = plt.subplots(3, 1, figsize=(9, 8), sharex=True,
                              gridspec_kw={"height_ratios": [2, 1, 1]})
    cores = ["#C44E52" if mes in destaques else "#4C72B0" for mes in tabela.index]

    eixos[0].bar(tabela.index, tabela["pct_casos"], color=cores, edgecolor="white")
    eixos[0].bar_label(eixos[0].containers[0], fmt="%.1f%%", padding=3)
    eixos[0].margins(y=0.12)
    eixos[0].set_title("Perfil mensal da dengue e do clima", loc="left")
    eixos[0].set_ylabel("% dos casos do ano")

    eixos[1].plot(tabela.index, tabela["tempmed"], marker="o", color="#DD8452")
    eixos[1].set_ylabel("Temperatura média (°C)")

    eixos[2].plot(tabela.index, tabela["umidmed"], marker="o", color="#55A868")
    eixos[2].set_ylabel("Umidade média (%)")
    eixos[2].set_xticks(range(1, 13))
    eixos[2].set_xticklabels(MESES)

    for ax in eixos:
        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.3)
        ax.spines[["top", "right"]].set_visible(False)

    plt.tight_layout()
    return eixos[0]


def plotar_heatmap_anual(tabela: pd.DataFrame, titulo: str = "") -> plt.Axes:
    """Mapa de calor município x ano. A cor está em escala logarítmica e o número é o valor real.
    Args:
        tabela: uma linha por município e uma coluna por ano
        titulo: título do gráfico
    Returns:
        plt.Axes: Área de plotagem"""

    fig, ax = plt.subplots(figsize=(13, 6))
    sns.heatmap(np.log10(1 + tabela), annot=tabela.round(0).astype(int), fmt="d", cmap="YlOrRd",
                cbar=False, linewidths=0.5, linecolor="white", annot_kws={"fontsize": 7}, ax=ax)

    ax.set_title(titulo, loc="left")
    ax.set_xlabel("")
    ax.set_ylabel("")
    plt.tight_layout()
    return ax


def plotar_barras_anuais(
    serie: pd.Series, referencia: float, titulo: str = "", rotulo: str = "",
    rotulo_referencia: str = "", cor: str = "#4C72B0",
) -> plt.Axes:
    """Uma barra por ano, com uma linha de referência tracejada.
    Args:
        serie: valores com o ano no índice
        referencia: valor da linha tracejada
        titulo: título do gráfico
        rotulo: rótulo do eixo dos valores
        rotulo_referencia: texto da legenda da linha
        cor: cor das barras
    Returns:
        plt.Axes: Área de plotagem"""

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(serie.index, serie.values, color=cor, edgecolor="white")
    ax.bar_label(ax.containers[0], fmt="%.0f", padding=3)
    ax.axhline(referencia, color="#C44E52", linestyle="--", label=rotulo_referencia)

    ax.set_xticks(serie.index)
    ax.set_xticklabels(serie.index, rotation=45)
    ax.set_ylim(0, 110)
    ax.set_yticks(range(0, 101, 20))
    ax.set_title(titulo, loc="left")
    ax.set_ylabel(rotulo)
    ax.legend(frameon=False, loc="upper right")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    return ax


def plotar_curva_atraso(correlacoes: pd.DataFrame, titulo: str = "", unidade: str = "semanas") -> plt.Axes:
    """Uma linha por variável: correlação com os casos em cada atraso.
    Args:
        correlacoes: índice = atraso, uma coluna por variável
        titulo: título do gráfico
        unidade: unidade do atraso, usada nos textos do gráfico
    Returns:
        plt.Axes: Área de plotagem"""

    cores = ["#DD8452", "#55A868"]

    fig, ax = plt.subplots(figsize=(9, 4.5))
    for coluna, cor in zip(correlacoes.columns, cores):
        ax.plot(correlacoes.index, correlacoes[coluna], marker="o", markersize=4, color=cor, label=coluna)
        melhor = correlacoes[coluna].idxmax()
        ax.annotate(f"{correlacoes[coluna].max():.2f}\n({melhor} {unidade})", (melhor, correlacoes[coluna].max()),
                    textcoords="offset points", xytext=(0, 8), ha="center", color=cor)

    ax.axhline(0, color="#333333", linewidth=0.8)
    ax.set_xticks(correlacoes.index)
    ax.margins(y=0.2)
    ax.set_title(titulo, loc="left")
    ax.set_xlabel(f"Atraso do clima ({unidade})")
    ax.set_ylabel("Correlação com a incidência")
    ax.legend(frameon=False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    return ax


def plotar_dispersao_anos(
    x: pd.Series, y: pd.Series, titulo: str = "", rotulo_x: str = "", rotulo_y: str = "",
    cor: str = "#4C72B0",
) -> plt.Axes:
    """Dispersão com um ponto por ano, com o ano escrito ao lado de cada ponto.
    Args:
        x: valores do eixo x, com o ano no índice
        y: valores do eixo y, com o ano no índice
        titulo: título do gráfico
        rotulo_x: rótulo do eixo x
        rotulo_y: rótulo do eixo y
        cor: cor dos pontos
    Returns:
        plt.Axes: Área de plotagem"""

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(x, y, s=40, color=cor, alpha=0.8)
    for ano in x.index:
        ax.annotate(str(ano), (x[ano], y[ano]), textcoords="offset points", xytext=(5, 4), fontsize=8)

    ax.set_title(titulo, loc="left")
    ax.set_xlabel(rotulo_x)
    ax.set_ylabel(rotulo_y)
    ax.set_axisbelow(True)
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    return ax