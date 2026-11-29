# Análise Inferencial da Dengue na Baixada Fluminense

> Projeto da disciplina de Extensão II — Análise e Desenvolvimento de Sistemas, FAETERJ Paracambi.

Projeto de análise de dados epidemiológicos semanais do [InfoDengue](https://info.dengue.mat.br) para os 13 municípios da Baixada Fluminense. O trabalho abrange coleta, preparação e análise exploratória e inferencial, com investigações sobre sazonalidade, clima e evolução temporal da dengue.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white) ![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logoColor=white) ![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge&logoColor=white)

## Principais descobertas

A análise de 16 anos de dados semanais de dengue (2010 a 2025) em 13 municípios da Baixada Fluminense buscou entender **quando** a doença cresce, **o que** se associa a esse crescimento e **como** ela varia de um ano para o outro.

1. **Sazonalidade clara:** março e abril concentram cerca de 40% dos casos do ano, e em 13 dos 16 anos os meses quentes tiveram mais casos que o esperado (indício moderado, com poucos anos).
2. **A temperatura se antecipa aos casos:** o calor está associado a mais casos cerca de 11 semanas depois (correlação moderada, `rho` = 0.48), mas o p-valor não é conclusivo e parte da relação pode vir só do calendário. A umidade não mostrou relação.
3. **Variação enorme entre anos:** a incidência anual vai de 16 casos por 100 mil (2021) a 803 (2024), com anos de epidemia e de baixa em blocos de 2 a 3 anos.

## Índice

1. [Contexto e objetivo](#1-contexto-e-objetivo)
2. [Dados](#2-dados)
3. [Arquitetura do Projeto](#3-arquitetura-do-projeto)
4. [Preparação dos dados](#4-preparação-dos-dados)
5. [Hipóteses](#5-hipóteses)
6. [Limitações](#7-limitações)
7. [Estrutura do projeto](#8-estrutura-do-projeto)
9. [Como reproduzir](#9-como-reproduzir)
9. [Tecnologias](#10-tecnologias)
10. [Autor](#12-autor)

## 1. Contexto e objetivo

A dengue apresenta variações ao longo do tempo e entre territórios. Este projeto busca descrever essas variações na Baixada Fluminense e investigar, por meio de análise exploratória e inferencial, padrões temporais e possíveis relações entre indicadores epidemiológicos e climáticos.

Os 13 municípios analisados são: Belford Roxo, Duque de Caxias, Guapimirim, Itaguaí, Japeri, Magé, Mesquita, Nilópolis, Nova Iguaçu, Paracambi, Queimados, São João de Meriti e Seropédica.

## 2. Dados

- **Fonte epidemiológica:** [InfoDengue](https://info.dengue.mat.br/services/api).
- **Identificação dos municípios:** [API de localidades do IBGE](https://servicodados.ibge.gov.br/api/v1/localidades/estados/33/municipios).
- **Dicionário:** [Mosqlimate](https://api.mosqlimate.org/docs/pt/datastore/GET/infodengue/).
- **Período:** de 03/01/2010 a 01/11/2026, com 879 semanas por município (11.427 linhas no total). O ano de 2026 está incompleto, por isso os testes usam apenas os 16 anos completos, de 2010 a 2025.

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

## 4. Preparação dos dados

O notebook [01_preparacao_dados.ipynb](notebooks/01_preparacao_dados.ipynb) parte da base consolidada (`data/interim/dengue_baixada.csv`) e grava a base limpa em `data/processed/dengue_baixada_limpa.parquet`. Antes de qualquer tratamento, a chave `geocodigo` + `se` foi verificada: não há nulos nem duplicatas, e todas as semanas têm 7 dias de intervalo. Cada um dos 13 municípios tem as mesmas 879 semanas, o que dá 11.427 linhas.

**Colunas removidas:** `casprov_est`, `casprov_est_min`, `casprov_est_max` e `casconf` estavam 100% vazias; `localidade_id` era constante com o valor 0; `id` gerava redundância com as chaves compostas; `versao_modelo` é de uso interno; `casos_acumulados_ano` era constante por município e `pop` foi usada no cálculo de `p_inc100k`.

**Valores ausentes.** As colunas de temperatura e umidade estavam vazias nas mesmas 251 linhas (2.2% da base), concentradas em 2017 e 2020. Foram preenchidas com a mediana do município na mesma estação do ano e marcadas em `clima_preenchido`. Os 5 nulos de `transmissao` são de Itaguaí e receberam 0, o mesmo valor dos outros 12 municípios nessas semanas, e a coluna virou inteira.

**Valores inconsistentes ou fora do esperado.** Em 65 linhas (0.57%), `casprov` era maior que `casos` e foi limitada ao valor de `casos`. A temperatura de Mesquita, cerca de 4 °C mais fria que a dos demais municípios, foi substituída pela média semanal dos vizinhos e marcada em `temp_substituida`. O pico de 447 casos por 100 mil em Paracambi no dia 11/05/2025 foi mantido, pois coincide com um surto noticiado na cidade.

**Novas variáveis.** Foram criadas as colunas `estacao` para o preenchimento do clima, `ano` e `mes` são usadas nas análises temporais, além das duas marcações `clima_preenchido` e `temp_substituida`.

## 5. Hipóteses

A análise dos dados parte de três hipóteses sobre a dengue na Baixada Fluminense, uma para cada dimensão dos dados: o calendário, o clima e a evolução ao longo dos anos.

### H1: Sazonalidade

A incidência de dengue na Baixada Fluminense varia ao longo do ano e se concentra nos meses mais quentes e úmidos.

**Resultado: indício moderado para o calor; para a umidade, só na aparência.**

- Março e abril concentram cerca de 40% dos casos do ano. De julho a novembro, a dengue fica em torno de 2% a 3% ao mês.
- Em 13 dos 16 anos, a parcela de casos nos meses quentes passou do esperado (teste de sinal, p = 0,021). O teste supõe anos independentes, e os anos de epidemia vêm em sequência; com 12 de 16 anos o p seria 0,077, então o resultado é sensível.
- Para a umidade o teste também passa (16 dos 16 anos), mas o motivo provável é o calendário: ela varia pouco ao longo do ano e coincide com a época de mais casos.
- O pico de casos não cai nos meses mais quentes (janeiro e fevereiro), e sim 1 a 2 meses depois.

### H2: Clima

Semanas mais quentes e úmidas são seguidas por semanas com mais casos.

**Resultado: parcial. Indício para a temperatura, não para a umidade.**

- A temperatura tem correlação moderada com a incidência das semanas seguintes (Spearman), que chega ao máximo com 11 semanas de atraso (`rho` = 0.48), ou seja, cerca de 2 a 3 meses depois.
- A umidade não mostra relação (`rho` = 0.05, p = 0.19).
- O p-valor da temperatura não é conclusivo: semanas seguidas se parecem, o atraso foi escolhido entre 21 opções e calor e dengue seguem o mesmo ciclo anual. Vale mais o tamanho da correlação e o formato da curva.
- Sem a temperatura de Mesquita e sem as linhas de clima preenchidas, o resultado não muda (`rho` = 0.48 nas três versões).

### H3: Evolução temporal

A incidência de dengue na Baixada Fluminense varia muito de um ano para outro, alternando anos de epidemia com anos de baixa incidência.

**Resultado: confirmada pelos números.**

- A incidência anual vai de 16 casos por 100 mil em 2021 a 803 em 2024, uma diferença de mais de 50 vezes.
- O Kruskal-Wallis aponta na mesma direção, mas o p-valor não é conclusivo, porque as semanas de um mesmo ano se parecem.
- Epidemias e anos de baixa vêm em blocos de 2 a 3 anos, e não alternados um a um.

## 6. Limitações

- Casos estimados, incidência e outros indicadores do InfoDengue são produzidos por metodologias epidemiológicas e podem diferir de contagens observadas.
- Os dados das semanas recentes podem ser revisados devido ao atraso nas notificações.
- A disponibilidade e o preenchimento das variáveis climáticas podem variar; as decisões de tratamento devem ser consideradas na interpretação dos resultados. O preenchimento usa o clima típico da estação, e não o clima real das semanas sem dado. A temperatura de Mesquita é uma estimativa, e não uma medição; refiz a correlação da H2 sem essa substituição e sem o preenchimento, e o resultado não mudou.
- A incidência da região é a média simples da incidência dos 13 municípios, sem ponderar pela população.
- Temperatura e dengue têm ciclo anual, então parte da correlação da H2 pode vir só do calendário.
- Semanas seguidas e anos em sequência não são independentes, então os p-valores do teste de sinal (H1), da correlação (H2) e do Kruskal-Wallis (H3) não são conclusivos.
- O melhor atraso da H2 foi escolhido entre 21 opções, o que deixa o p-valor desse atraso otimista.
- Associações observadas não demonstram, por si só, uma relação causal.
- Este é um projeto acadêmico, não uma ferramenta de vigilância em saúde.

## 7. Estrutura do projeto

```text
.
├── data/                       # gerada localmente (não versionada)
│   ├── raw/                    # arquivos coletados por município
│   ├── interim/                # dados consolidados
│   └── processed/              # dados preparados para análise
├── images/
│   └── arquitetura_projeto.png
├── notebooks/
│   ├── 01_preparacao_dados.ipynb
│   └── 02_analise_inferencial.ipynb
├── src/
│   ├── ingestao/               # extração e consolidação dos dados
│   │   ├── extracao_dados.py
│   │   └── concatenacao_dados.py
│   ├── preparacao/             # avaliação e visualização dos dados brutos
│   │   ├── qualidade.py
│   │   └── dataviz_preparacao.py
│   └── analise/                # visualizações da análise inferencial
│       └── dataviz_analise.py
├── LICENSE
├── pixi.toml
├── pixi.lock
├── pyproject.toml
└── README.md
```

## 8. Como reproduzir

### 8.1 Instalar o Pixi

É necessário ter o [Pixi](https://pixi.prefix.dev/latest/installation/) instalado para criar o ambiente com as dependências do projeto.

**Windows:**

```powershell
powershell -ExecutionPolicy Bypass -c "irm -useb https://pixi.sh/install.ps1 | iex"
```

**Linux ou macOS:**

```bash
curl -fsSL https://pixi.sh/install.sh | sh
```

### 8.2 Obter o projeto e instalar as dependências

Baixe o [repositório](https://github.com/rafamarqsdev24/infodengue_fiocruz) como ZIP ou clone-o:

```bash
git clone https://github.com/rafamarqsdev24/infodengue_fiocruz.git
cd infodengue_fiocruz
pixi install
```

O projeto usa Python 3.13 ou superior; o Pixi cuida disso na instalação.

### 8.3 Executar a coleta e a consolidação

A pasta `data/` não vem no repositório, então é preciso gerar os dados. Com o ambiente instalado e conexão à internet disponível, execute no terminal:

```bash
pixi run python -m src.ingestao.extracao_dados
pixi run python -m src.ingestao.concatenacao_dados
```

A coleta grava um CSV para cada município em `data/raw/`. A consolidação exige os 13 arquivos e grava o resultado em `data/interim/dengue_baixada.csv`.

> Como o InfoDengue atualiza os dados toda semana, os números podem ficar um pouco diferentes dos apresentados nos notebooks.

### 8.4 Executar os notebooks

Abra os notebooks de `notebooks/` no VS Code e selecione como kernel o ambiente do Pixi (`.pixi/envs/default`). Execute-os na ordem abaixo, pois o segundo lê a base gerada pelo primeiro (`data/processed/dengue_baixada_limpa.parquet`).

| Ordem | Notebook | O que ele faz |
| :---: | :-- | :-- |
|   1   | `01_preparacao_dados.ipynb` | Diagnóstico e limpeza da base bruta |
|   2   | `02_analise_inferencial.ipynb` | Testes de hipóteses e visualização dos dados |

## 9. Tecnologias

- **Python:** linguagem do projeto
- **Pandas e NumPy:** manipulação e análise de dados
- **SciPy:** estatística inferencial
- **Matplotlib e Seaborn:** visualização de dados
- **Requests:** consumo das APIs do IBGE e do InfoDengue
- **Pixi:** gerenciamento do ambiente e das dependências

## 10. Autor

**Rafael Marques** — estudante de Análise e Desenvolvimento de Sistemas, FAETERJ Paracambi.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rafamarques12/) [![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rafamarqsdev24) [![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:rafaelmarques.dev24@gmail.com)