# Análise Inferencial da Dengue na Baixada Fluminense

> Projeto da disciplina de Extensão II — Análise e Desenvolvimento de Sistemas, FAETERJ Paracambi.

Projeto de análise de dados epidemiológicos semanais do [InfoDengue](https://info.dengue.mat.br) para os 13 municípios da Baixada Fluminense. O trabalho abrange coleta, preparação e análise exploratória e inferencial, com investigações sobre sazonalidade, clima e evolução temporal da dengue.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)


## Índice

1. [Contexto e objetivo](#1-contexto-e-objetivo)
2. [Dados](#2-dados)
3. [Arquitetura do Projeto](#3-arquitetura-do-projeto)
4. [Hipóteses](#4-hipóteses)
5. [Limitações](#5-limitações)
6. [Estrutura do projeto](#6-estrutura-do-projeto)
7. [Como reproduzir](#7-como-reproduzir)
8. [Tecnologias](#8-tecnologias)
9. [Autor](#9-autor)

## 1. Contexto e objetivo

A dengue apresenta variações ao longo do tempo e entre territórios. Este projeto busca descrever essas variações na Baixada Fluminense e investigar, por meio de análise exploratória e inferencial, padrões temporais e possíveis relações entre indicadores epidemiológicos e climáticos.

## 2. Dados

- **Fonte epidemiológica:** [InfoDengue](https://info.dengue.mat.br/services/api).
- **Identificação dos municípios:** [API de localidades do IBGE](https://servicodados.ibge.gov.br/api/v1/localidades/estados/33/municipios).
- **Dicionário:** [Mosqlimate](https://api.mosqlimate.org/docs/pt/datastore/GET/infodengue/).
- **Período:** 16 anos, de 03/01/2010 a 01/11/2026

| **Nome da coluna** | **Significado** |
| :--- | :--- |
| `geocodigo` | Código IBGE do município. |
| `se` | Semana epidemiológica. |
| `municipio_nome` | Nome do município. |
| `data_inise` | Data de início da semana epidemiológica. |
| `casos_est` | Número estimado de casos por semana usando o modelo nowcasting. |
| `casos_est_min` | Limite inferior do intervalo de credibilidade dos casos estimados. |
| `casos_est_max` | Limite superior do intervalo de credibilidade dos casos estimados. |
| `casos` | Número de casos notificados por semana. |
| `p_rt1` | Probabilidade de o número reprodutivo ser maior que 1. |
| `p_inc100k` | Taxa de incidência estimada por 100 mil habitantes. |
| `nivel` | Classificação do nível de alerta epidemiológico. |
| `rt` | Estimativa pontual do número reprodutivo de casos. |
| `tempmin` | Média semanal das temperaturas diárias mínimas. |
| `umidmax` | Média semanal da umidade diária máxima. |
| `receptivo` | Indicador de receptividade climática para a proliferação do mosquito transmissor. |
| `transmissao` | Indicador de evidência de transmissão sustentada da dengue. |
| `nivel_inc` | Classificação da incidência estimada em relação aos limiares epidemiológicos. |
| `umidmed` | Média semanal da umidade diária média. |
| `umidmin` | Média semanal da umidade diária mínima. |
| `tempmed` | Média semanal das temperaturas diárias médias. |
| `tempmax` | Média semanal das temperaturas diárias máximas. |
| `casprov` | Número provável de casos por semana, considerando os casos notificados e descartados. |
| `ano` | Ano extraído da `data_inise`. |
| `mes` | Mês extraído da `data_inise`. |
| `estacao` | Estação do ano extraída da `data_inise`. |
| `clima_preenchido` | Indicador de registros climáticos que passaram por imputação. |
| `temp_substituida` | Indicador de registros de temperatura que passaram por substituição. |

## 3. Arquitetura do Projeto

O pipeline de dados do projeto foi estruturado de forma linear e modular, dividido em quatro etapas principais: coleta automatizada via APIs públicas; consolidação dos 13 municípios em um arquivo; tratamento e padronização das colunas; e por fim, o consumo dos dados limpos para análises inferenciais.

![](images/arquitetura_projeto.png)

> O fluxo de coleta e consolidação está nos módulos em `src/ingestao/`. Os notebooks documentam a [preparação dos dados](notebooks/01_preparacao_dados.ipynb) e a [análise inferencial](notebooks/02_analise_inferencial.ipynb).

## 4. Hipóteses

A análise dos dados parte de três hipóteses sobre a dengue na Baixada Fluminense, uma para cada dimensão dos dados: o calendário, o clima e a evolução ao longo dos anos.

### H1: Sazonalidade

A incidência de dengue na Baixada Fluminense varia ao longo do ano e se concentra nos meses mais quentes e úmidos.

### H2: Clima

Semanas mais quentes e úmidas são seguidas por semanas com mais casos.

### H3: Evolução temporal

A incidência de dengue na Baixada Fluminense varia muito de um ano para outro, alternando anos de epidemia com anos de baixa incidência.

## 5. Limitações

- Casos estimados, incidência e outros indicadores do InfoDengue são produzidos por metodologias epidemiológicas e podem diferir de contagens observadas.
- Os dados das semanas recentes podem ser revisados devido ao atraso nas notificações.
- A disponibilidade e o preenchimento das variáveis climáticas podem variar; as decisões de tratamento devem ser consideradas na interpretação dos resultados.
- Associações observadas não demonstram, por si só, uma relação causal.
- Este é um projeto acadêmico, não uma ferramenta de vigilância em saúde.

## 6. Estrutura do projeto

```text
.
├── data/
│   ├── raw/          # arquivos coletados por município
│   ├── interim/      # dados consolidados
│   └── processed/    # dados preparados para análise
├── notebooks/
│   ├── 01_preparacao_dados.ipynb
│   └── 02_analise_inferencial.ipynb
├── src/
│   ├── ingestao/     # extração e consolidação dos dados
│   ├── dataviz.py    # funções de visualização
│   └── qualidade.py  # funções de avaliação dos dados
├── pixi.toml
├── pixi.lock
└── README.md
```

## 7. Como reproduzir

### 7.1 Instalar o Pixi

É necessário ter o [Pixi](https://pixi.prefix.dev/latest/installation/) instalado para criar o ambiente com as dependências do projeto.

**Windows:**

```powershell
powershell -ExecutionPolicy Bypass -c "irm -useb https://pixi.sh/install.ps1 | iex"
```

**Linux ou macOS:**

```bash
curl -fsSL https://pixi.sh/install.sh | sh
```

### 7.2 Obter o projeto e instalar as dependências

Baixe o [repositório](https://github.com/rafamarqsdev24/infodengue_fiocruz) como ZIP ou clone-o:

```bash
git clone https://github.com/rafamarqsdev24/infodengue_fiocruz.git
cd infodengue_fiocruz
pixi install
```

### 7.3 Executar a coleta e a consolidação

Com o ambiente instalado e conexão à internet disponível, execute no terminal:

```bash
pixi run python -m src.ingestao.extracao_dados
pixi run python -m src.ingestao.concatenacao_dados
```

A coleta grava um CSV para cada município em `data/raw/`. A consolidação exige os 13 arquivos e grava o resultado em `data/interim/`. Em seguida, use os notebooks em `notebooks/` para preparar os dados e realizar a análise. 

| Ordem | Notebook | O que ele faz |
| :---: | :-- | :-- |
|   1   | `01_preparacao_dados.ipynb` | Diagnóstico e limpeza da base bruta |
|   2   | `02_analise_inferencial.ipynb` | Testes de hipóteses e visualização dos dados |

## 8. Tecnologias

- **Python:** linguagem do projeto
- **Pandas e NumPy:** manipulação e análise de dados
- **SciPy:** estatística inferencial
- **Matplotlib e Seaborn:** visualização de dados
- **Requests:** consumo das APIs do IBGE e do InfoDengue
- **PyArrow:** suporte ao formato Parquet
- **Jupyter e ipykernel:** execução dos notebooks
- **Pixi:** gerenciamento do ambiente e das dependências

## 9. Autor

**Rafael Marques** — estudante de Análise e Desenvolvimento de Sistemas, FAETERJ Paracambi.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rafamarques12/) [![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rafamarqsdev24) [![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:rafaelmarques.dev24@gmail.com)
