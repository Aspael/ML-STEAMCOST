<div align="center">

<img src="assets/diagrams/banner-en.svg" alt="Steam Game Success Predictor" width="100%"/>

<a href="#english"><img src="https://img.shields.io/badge/README-English-1f6feb?style=for-the-badge" alt="English"/></a>
<a href="#portugues"><img src="https://img.shields.io/badge/README-Portugu%C3%AAs-3fb950?style=for-the-badge" alt="Português"/></a>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1000&color=66C0F4&center=true&vCenter=true&width=760&lines=Predicting+game+success+on+Steam;Prevendo+o+sucesso+de+jogos+na+Steam;Machine+Learning+%2B+LangChain;CRISP-DM+in+6+stages+%7C+CRISP-DM+em+6+etapas;Cookiecutter+Data+Science" alt="Typing SVG"/>

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Kaggle](https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)
![Steam](https://img.shields.io/badge/Steam-000000?style=for-the-badge&logo=steam&logoColor=white)

![CRISP-DM](https://img.shields.io/badge/CRISP--DM-6%20stages-blueviolet?style=flat-square)
![Cookiecutter](https://img.shields.io/badge/Cookiecutter-Data%20Science-orange?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

</div>

<img src="assets/diagrams/divider.svg" width="100%"/>

<a id="english"></a>

# English

## Table of Contents

- [Problem and Solution](#en-problem)
- [CRISP-DM Methodology](#en-crisp)
- [Exploration Insights](#en-insights)
- [Data Pipeline](#en-pipeline)
- [LangChain in the Project](#en-langchain)
- [Project Organization (Cookiecutter Data Science)](#en-structure)
- [Getting Started](#en-start)
- [Tech Stack](#en-stack)

<a id="en-problem"></a>

## Problem and Solution

<table>
<tr>
<td width="50%" valign="top">

### Problem

Steam receives **tens of thousands of new games** and most of them go unnoticed.
Indie developers and publishers have to decide **price, genres, platforms and
languages** without knowing what actually relates to a game's success.

> **Business question:** *Which characteristics of a game increase its chance of being
> well reviewed and reaching an audience, and how can we predict that before launch?*

</td>
<td width="50%" valign="top">

### Solution

1. **ML model** that estimates the probability of a game being **well reviewed**
   (share of positive reviews) from metadata known before launch.
2. **LangChain assistant** that answers natural-language questions about the catalog
   and explains the predictions (*"Why does this game have a low chance?"*).
3. **Reports and visualizations** with the most relevant factors for decision-making.

</td>
</tr>
</table>

<a id="en-crisp"></a>

## CRISP-DM Methodology

<div align="center">
<img src="assets/diagrams/crisp-dm-en.svg" alt="Animated CRISP-DM cycle" width="460"/>
</div>

The project follows **CRISP-DM** (*Cross-Industry Standard Process for Data Mining*), an
**iterative** 6-stage cycle: the outcome of one stage can send the work back to earlier ones.

```mermaid
flowchart LR
    A[1. Business] <--> B[2. Data]
    B --> C[3. Preparation]
    C <--> D[4. Modeling]
    D --> E[5. Evaluation]
    E -->|approved| F[6. Deployment]
    E -.->|revise| A
    F -.->|new cycle| A

    style A fill:#1f6feb,color:#fff
    style B fill:#8957e5,color:#fff
    style C fill:#db61a2,color:#fff
    style D fill:#f0883e,color:#fff
    style E fill:#d29922,color:#fff
    style F fill:#3fb950,color:#fff
```

<details open>
<summary><b>1. Business Understanding</b></summary>

| | |
|---|---|
| **Problem** | Developers don't know which factors make a game well received. |
| **Business goal** | Support pricing, genre, platform and localization decisions before launch. |
| **ML goal** | Classify games as **well reviewed** (>= 80% positive reviews) or not. |
| **Success criteria** | F1-score >= 0.70 and factors that end users can understand. |
| **Deliverable** | `docs/` with problem definition, assumptions and constraints. |

</details>

<details>
<summary><b>2. Data Understanding</b></summary>

| | |
|---|---|
| **Source** | [Steam Games Dataset (Kaggle)](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset), `data/raw/games.csv` / `games.json` |
| **Key variables** | `Price`, `Genres`, `Tags`, `Categories`, `Supported languages`, `Windows/Mac/Linux`, `Release date`, `Positive`, `Negative`, `Estimated owners`, `Metacritic score` |
| **Activities** | EDA, distributions, correlations, missing values, outliers, data quality. |
| **Deliverable** | [`notebooks/exploracao.ipynb`](notebooks/exploracao.ipynb) + insights in [`docs/insights-exploracao.md`](docs/insights-exploracao.md) |

</details>

<details>
<summary><b>3. Data Preparation</b></summary>

| | |
|---|---|
| **Cleaning** | Drop games with too few reviews, handle nulls, standardize dates and prices. |
| **Feature engineering** | `positive_ratio`, one-hot genres/tags, number of languages, release year/month, platform flags. |
| **Outputs** | `data/interim/` (intermediate) to `data/processed/` (model-ready). |
| **Caution** | Avoid *data leakage*: nothing that only exists after launch is used as a feature. |

</details>

<details>
<summary><b>4. Modeling</b></summary>

| | |
|---|---|
| **Baseline** | Logistic Regression |
| **Candidate models** | Random Forest, Gradient Boosting (scikit-learn) |
| **Validation** | Stratified train/test split + *k-fold* cross-validation |
| **Tuning** | `GridSearchCV` / `RandomizedSearchCV` |
| **Outputs** | Serialized models in `models/` |

</details>

<details>
<summary><b>5. Evaluation</b></summary>

| | |
|---|---|
| **Technical metrics** | Accuracy, Precision, Recall, **F1**, ROC-AUC, confusion matrix |
| **Explainability** | Feature importance / analysis of the most influential factors |
| **Business evaluation** | Does the model answer the stage 1 question? If not, restart the cycle. |
| **Deliverable** | Report in `reports/` |

</details>

<details>
<summary><b>6. Deployment</b></summary>

| | |
|---|---|
| **Product** | **LangChain** assistant that queries the data and the trained model. |
| **Interface** | Notebook / CLI (Typer), evolving into a web app. |
| **Monitoring** | Periodic retraining with new dataset dumps. |
| **Documentation** | `docs/` + this README. |

</details>

<a id="en-insights"></a>

## Exploration Insights

Findings from [`notebooks/exploracao.ipynb`](notebooks/exploracao.ipynb) on `data/raw/games.csv` (**125,855 games, 40 columns**).
Full write-up with numbers and the cleaning to-do list: [`docs/insights-exploracao.md`](docs/insights-exploracao.md) (in Portuguese).

| Topic | What we learned |
|---|---|
| **File structure** | The CSV header has 39 names for 40 fields: `Discount` and `DLC count` are merged into `DiscountDLC count`. Reading it as-is shifts every later column. |
| **Duplicates** | No repeated `AppID` (it is a reliable key). 2,218 rows share a `Name`, mostly different games or editions, so we don't deduplicate by name. |
| **Missing values** | `Movies` is 100% empty and `Score rank` is 99.97% empty. Many gaps are disguised: `[]` lists, `0` meaning "no score" (`User score` 99.97%, `Metacritic score` 96.6%) and the `0 - 0` owners range (19.5%). |
| **Types** | `Estimated owners` is a text range; languages are Python lists stored as text; genres, tags and categories are comma-separated. |
| **Outliers** | Most numeric columns are mostly zeros with a long right tail (playtime up to ~6.5 years, Peak CCU over 1M). With so many zeros the IQR is 0, so limits must be computed on values > 0. Extremes are real hits, so we transform (log) instead of removing them. |
| **Target** | 34% of games have no reviews. 56,662 have 10+ reviews; among them the median share of positive reviews is 81%. |
| **Anomalies** | 8,424 names look like demos, playtests or betas; 2,494 games have recommendations but no reviews; 692 developers have more than one spelling. |
| **Data leakage** | Owners, Peak CCU, reviews, recommendations, playtime and scores only exist after launch and can't be model inputs. |

<a id="en-pipeline"></a>

## Data Pipeline

<div align="center">
<img src="assets/diagrams/pipeline-en.svg" alt="Animated data pipeline" width="100%"/>
</div>

<a id="en-langchain"></a>

## LangChain in the Project

**LangChain** connects an LLM to the project's data and model, turning the analysis into
something anyone can query in natural language.

<div align="center">
<img src="assets/diagrams/langchain-en.svg" alt="Animated LangChain agent flow" width="100%"/>
</div>

| Component | Purpose |
|---|---|
| **Tools** | Query the processed DataFrame and call the prediction model |
| **RAG** | Semantic search over game descriptions (`About the game`) to recommend similar games |
| **Prompt templates** | Explain predictions in plain language |

**Example questions:**

```text
> Which genres have the highest share of positive reviews since 2020?
> Does a $5.99 Windows-only roguelike in English have a good chance of being well reviewed?
> Recommend games similar to "Hollow Knight" priced under $5.
```

<a id="en-structure"></a>

## Project Organization (Cookiecutter Data Science)

Structure based on the [**Cookiecutter Data Science**](https://cookiecutter-data-science.drivendata.org/)
template, which standardizes data analysis projects so they are **reproducible** and easy to navigate.

```
steam_ML/
├── LICENSE
├── Makefile           <- Convenience commands (`make requirements`, `make lint`)
├── README.md          <- This file
├── assets             <- Visual resources for the README and presentations
│   ├── diagrams       <- Animated SVGs (banner, CRISP-DM cycle, pipeline, LangChain)
│   ├── gifs           <- Animations and demos
│   └── images         <- Static images
├── data
│   ├── external       <- Third-party data
│   ├── interim        <- Intermediate transformed data          (CRISP-DM 3)
│   ├── processed      <- Final datasets for modeling            (CRISP-DM 3)
│   └── raw            <- Original, immutable data (Kaggle)      (CRISP-DM 2)
├── docs               <- Documentation and problem definition   (CRISP-DM 1)
├── models             <- Trained and serialized models          (CRISP-DM 4)
├── notebooks          <- Notebooks: `number-initials-description` (CRISP-DM 2-5)
│                         e.g. `1.0-gc-initial-exploration`
├── pyproject.toml     <- Project and tooling configuration (ruff)
├── references         <- Data dictionaries and supporting material
├── reports            <- Generated reports (HTML, PDF...)       (CRISP-DM 5)
│   └── figures        <- Charts used in the reports
└── requirements.txt   <- Environment dependencies
```

> **Golden rule:** `data/raw` is never edited. Every transformation writes new files to `interim/` or `processed/`.

<a id="en-start"></a>

## Getting Started

```bash
# 1. Clone the project
git clone <repo-url> && cd steam_ML

# 2. Create the virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS

# 3. Install dependencies
pip install -r requirements.txt   # or: make requirements

# 4. Environment variables (Kaggle and LLM key)
copy .env.example .env            # Windows  |  cp .env.example .env
```

### Download the data

The `data/` folder is **not versioned** (the files are hundreds of MB; see `.gitignore`).
Only the empty folder structure is in the repository. Download the dataset before running the notebooks:

**Dataset:** [Steam Games Dataset, by Martin Bustos (Kaggle, MIT license)](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset)

**Option 1: manual.** Download the zip from the link above and extract `games.csv` (and optionally `games.json`) into `data/raw/`.

**Option 2: kagglehub.** Requires `KAGGLE_USERNAME` and `KAGGLE_KEY` in `.env` (or a logged-in Kaggle account).

```bash
python -c "import kagglehub, shutil; shutil.copytree(kagglehub.dataset_download('fronkongames/steam-games-dataset'), 'data/raw', dirs_exist_ok=True)"
```

Then run the notebooks in order to rebuild the processed data:

| # | Notebook | Reads | Writes |
|---|---|---|---|
| 1 | [`exploracao.ipynb`](notebooks/exploracao.ipynb) | `data/raw/games.csv` | nothing (exploration only) |
| 2 | [`preprocessamento.ipynb`](notebooks/preprocessamento.ipynb) | `data/raw/games.csv` | `data/processed/games_limpo.csv`, `data/interim/games_preprocessado.csv` |
| 3 | [`feature_engineering.ipynb`](notebooks/feature_engineering.ipynb) | `data/interim/games_preprocessado.csv` | `data/processed/games_features.csv`, `games_features_meta.json` |
| 4 | [`divisao_treino_teste.ipynb`](notebooks/divisao_treino_teste.ipynb) | `data/processed/games_features.csv` | `data/processed/treino.csv`, `teste.csv` |

> The dataset is updated on Kaggle over time. This project used the version with **125,855 games**; newer versions may give slightly different numbers.

<a id="en-stack"></a>

## Tech Stack

<div align="center">

| Category | Tools |
|:---:|:---:|
| **Language** | Python 3.11+ |
| **Data** | pandas · numpy · kagglehub |
| **Visualization** | matplotlib · seaborn |
| **Machine Learning** | scikit-learn |
| **LLM / Agents** | LangChain |
| **Quality** | ruff · loguru |
| **Environment** | Jupyter · Typer · python-dotenv |

</div>

<p align="right"><a href="#english">Back to top</a> · <a href="#portugues">Português</a></p>

<img src="assets/diagrams/divider.svg" width="100%"/>

<a id="portugues"></a>

<div align="center">
<img src="assets/diagrams/banner-pt.svg" alt="Previsão de Sucesso de Jogos na Steam" width="100%"/>
</div>

# Português

## Sumário

- [Problema e Solução](#pt-problema)
- [Metodologia CRISP-DM](#pt-crisp)
- [Insights da Exploração](#pt-insights)
- [Pipeline de Dados](#pt-pipeline)
- [LangChain no Projeto](#pt-langchain)
- [Organização do Projeto (Cookiecutter Data Science)](#pt-estrutura)
- [Como Começar](#pt-comecar)
- [Stack](#pt-stack)

<a id="pt-problema"></a>

## Problema e Solução

<table>
<tr>
<td width="50%" valign="top">

### Problema

A Steam recebe **dezenas de milhares de jogos novos** e a maioria passa despercebida.
Desenvolvedores indie e publishers precisam decidir **preço, gêneros, plataformas e
idiomas** sem saber o que de fato se relaciona com o sucesso de um jogo.

> **Pergunta de negócio:** *Quais características de um jogo aumentam a chance de ele
> ser bem avaliado e alcançar público, e como prever isso antes do lançamento?*

</td>
<td width="50%" valign="top">

### Solução

1. **Modelo de ML** que estima a probabilidade de um jogo ser **bem avaliado**
   (proporção de reviews positivas) a partir de metadados conhecidos antes do lançamento.
2. **Assistente com LangChain** que responde perguntas em linguagem natural sobre o
   catálogo e explica as previsões (*"Por que esse jogo tem baixa chance?"*).
3. **Relatórios e visualizações** com os fatores mais relevantes para tomada de decisão.

</td>
</tr>
</table>

<a id="pt-crisp"></a>

## Metodologia CRISP-DM

<div align="center">
<img src="assets/diagrams/crisp-dm-pt.svg" alt="Ciclo CRISP-DM animado" width="460"/>
</div>

O projeto segue o **CRISP-DM** (*Cross-Industry Standard Process for Data Mining*): um ciclo
**iterativo** de 6 etapas, em que o resultado de uma etapa pode levar de volta às anteriores.

```mermaid
flowchart LR
    A[1. Negócio] <--> B[2. Dados]
    B --> C[3. Preparação]
    C <--> D[4. Modelagem]
    D --> E[5. Avaliação]
    E -->|aprovado| F[6. Implantação]
    E -.->|revisar| A
    F -.->|novo ciclo| A

    style A fill:#1f6feb,color:#fff
    style B fill:#8957e5,color:#fff
    style C fill:#db61a2,color:#fff
    style D fill:#f0883e,color:#fff
    style E fill:#d29922,color:#fff
    style F fill:#3fb950,color:#fff
```

<details open>
<summary><b>1. Entendimento do Negócio</b></summary>

| | |
|---|---|
| **Problema** | Desenvolvedores não sabem quais fatores levam um jogo a ser bem recebido. |
| **Objetivo de negócio** | Apoiar decisões de preço, gênero, plataforma e localização antes do lançamento. |
| **Objetivo de ML** | Classificar jogos como **bem avaliados** (>= 80% de reviews positivas) ou não. |
| **Critério de sucesso** | F1-score >= 0,70 e fatores explicáveis para o usuário final. |
| **Entregável** | `docs/` com definição do problema, premissas e restrições. |

</details>

<details>
<summary><b>2. Entendimento dos Dados</b></summary>

| | |
|---|---|
| **Fonte** | [Steam Games Dataset (Kaggle)](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset), `data/raw/games.csv` / `games.json` |
| **Variáveis-chave** | `Price`, `Genres`, `Tags`, `Categories`, `Supported languages`, `Windows/Mac/Linux`, `Release date`, `Positive`, `Negative`, `Estimated owners`, `Metacritic score` |
| **Atividades** | EDA, distribuições, correlações, valores ausentes, outliers, qualidade dos dados. |
| **Entregável** | [`notebooks/exploracao.ipynb`](notebooks/exploracao.ipynb) + insights em [`docs/insights-exploracao.md`](docs/insights-exploracao.md) |

</details>

<details>
<summary><b>3. Preparação dos Dados</b></summary>

| | |
|---|---|
| **Limpeza** | Remover jogos sem reviews suficientes, tratar nulos, padronizar datas e preços. |
| **Feature engineering** | `positive_ratio`, one-hot de gêneros/tags, nº de idiomas, ano/mês de lançamento, flags de plataforma. |
| **Saídas** | `data/interim/` (intermediário) para `data/processed/` (pronto para modelagem). |
| **Cuidado** | Evitar *data leakage*: nada que só existe após o lançamento entra como feature. |

</details>

<details>
<summary><b>4. Modelagem</b></summary>

| | |
|---|---|
| **Baseline** | Regressão Logística |
| **Modelos candidatos** | Random Forest, Gradient Boosting (scikit-learn) |
| **Validação** | Train/test split estratificado + validação cruzada *k-fold* |
| **Ajuste** | `GridSearchCV` / `RandomizedSearchCV` |
| **Saídas** | Modelos serializados em `models/` |

</details>

<details>
<summary><b>5. Avaliação</b></summary>

| | |
|---|---|
| **Métricas técnicas** | Accuracy, Precision, Recall, **F1**, ROC-AUC, matriz de confusão |
| **Explicabilidade** | Importância de features / análise dos fatores que mais pesam |
| **Avaliação de negócio** | O modelo responde à pergunta da etapa 1? Se não, o ciclo recomeça. |
| **Entregável** | Relatório em `reports/` |

</details>

<details>
<summary><b>6. Implantação</b></summary>

| | |
|---|---|
| **Produto** | Assistente com **LangChain** que consulta os dados e o modelo treinado. |
| **Interface** | Notebook / CLI (Typer), evoluindo para app web. |
| **Monitoramento** | Re-treino periódico com novos dumps do dataset. |
| **Documentação** | `docs/` + este README. |

</details>

<a id="pt-insights"></a>

## Insights da Exploração

Achados do notebook [`notebooks/exploracao.ipynb`](notebooks/exploracao.ipynb) sobre `data/raw/games.csv` (**125.855 jogos, 40 colunas**).
Documento completo, com números e a lista de tarefas para a limpeza: [`docs/insights-exploracao.md`](docs/insights-exploracao.md).

| Tema | O que aprendemos |
|---|---|
| **Estrutura do arquivo** | O cabeçalho do CSV tem 39 nomes para 40 campos: `Discount` e `DLC count` vieram juntos em `DiscountDLC count`. Lido do jeito normal, todas as colunas seguintes ficam deslocadas. |
| **Duplicatas** | Nenhum `AppID` repetido (é uma chave confiável). 2.218 linhas repetem `Name`, quase sempre jogos ou edições diferentes, então não deduplicamos por nome. |
| **Valores nulos** | `Movies` está 100% vazia e `Score rank` 99,97%. Muitos ausentes são disfarçados: listas `[]`, `0` significando "sem nota" (`User score` 99,97%, `Metacritic score` 96,6%) e a faixa de donos `0 - 0` (19,5%). |
| **Tipos** | `Estimated owners` é uma faixa em texto; idiomas são listas Python guardadas como texto; gêneros, tags e categorias vêm separados por vírgula. |
| **Outliers** | A maioria das colunas numéricas é quase toda zero, com cauda longa à direita (playtime de até ~6,5 anos, Peak CCU acima de 1 milhão). Com tantos zeros o IQR é 0, então os limites devem ser calculados só nos valores > 0. Os extremos são jogos reais de sucesso, por isso transformamos (log) em vez de remover. |
| **Alvo** | 34% dos jogos não têm reviews. 56.662 têm 10 ou mais; entre eles, a mediana da proporção de reviews positivas é 81%. |
| **Anomalias** | 8.424 nomes parecem demos, playtests ou betas; 2.494 jogos têm recomendações mas nenhuma review; 692 desenvolvedores aparecem com mais de uma grafia. |
| **Data leakage** | Donos, Peak CCU, reviews, recomendações, playtime e notas só existem depois do lançamento e não podem entrar no modelo. |

<a id="pt-pipeline"></a>

## Pipeline de Dados

<div align="center">
<img src="assets/diagrams/pipeline-pt.svg" alt="Pipeline de dados animado" width="100%"/>
</div>

<a id="pt-langchain"></a>

## LangChain no Projeto

O **LangChain** conecta um LLM aos dados e ao modelo do projeto, transformando a análise
em algo que qualquer pessoa consegue consultar em linguagem natural.

<div align="center">
<img src="assets/diagrams/langchain-pt.svg" alt="Fluxo animado do agente LangChain" width="100%"/>
</div>

| Componente | Uso |
|---|---|
| **Tools** | Consultar o DataFrame processado e chamar o modelo de previsão |
| **RAG** | Busca semântica nas descrições (`About the game`) para recomendar jogos similares |
| **Prompt templates** | Explicar as previsões em linguagem simples |

**Exemplos de perguntas:**

```text
> Quais gêneros têm a maior proporção de reviews positivas desde 2020?
> Um roguelike de R$ 29,90, só para Windows e em inglês, tem boa chance de ser bem avaliado?
> Me recomende jogos parecidos com "Hollow Knight" com preço abaixo de R$ 20.
```

<a id="pt-estrutura"></a>

## Organização do Projeto (Cookiecutter Data Science)

Estrutura baseada no template [**Cookiecutter Data Science**](https://cookiecutter-data-science.drivendata.org/),
que padroniza projetos de análise de dados para serem **reprodutíveis** e fáceis de navegar.

```
steam_ML/
├── LICENSE
├── Makefile           <- Comandos de conveniência (`make requirements`, `make lint`)
├── README.md          <- Este arquivo
├── assets             <- Recursos visuais do README e apresentações
│   ├── diagrams       <- SVGs animados (banner, ciclo CRISP-DM, pipeline, LangChain)
│   ├── gifs           <- Animações e demos
│   └── images         <- Imagens estáticas
├── data
│   ├── external       <- Dados de fontes de terceiros
│   ├── interim        <- Dados intermediários já transformados  (CRISP-DM 3)
│   ├── processed      <- Datasets finais para modelagem         (CRISP-DM 3)
│   └── raw            <- Dados originais e imutáveis (Kaggle)   (CRISP-DM 2)
├── docs               <- Documentação e definição do problema   (CRISP-DM 1)
├── models             <- Modelos treinados e serializados       (CRISP-DM 4)
├── notebooks          <- Notebooks: `número-iniciais-descrição` (CRISP-DM 2-5)
│                         ex.: `1.0-gc-exploracao-inicial`
├── pyproject.toml     <- Configuração do projeto e ferramentas (ruff)
├── references         <- Dicionários de dados e materiais de apoio
├── reports            <- Relatórios gerados (HTML, PDF...)      (CRISP-DM 5)
│   └── figures        <- Gráficos usados nos relatórios
└── requirements.txt   <- Dependências do ambiente
```

> **Regra de ouro:** `data/raw` nunca é editado. Toda transformação gera arquivos novos em `interim/` ou `processed/`.

<a id="pt-comecar"></a>

## Como Começar

```bash
# 1. Clonar o projeto
git clone <url-do-repo> && cd steam_ML

# 2. Criar o ambiente virtual
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS

# 3. Instalar dependências
pip install -r requirements.txt   # ou: make requirements

# 4. Variáveis de ambiente (Kaggle e chave do LLM)
copy .env.example .env            # Windows  |  cp .env.example .env
```

### Baixar os dados

A pasta `data/` **não é versionada**: os arquivos têm centenas de MB (veja o `.gitignore`).
No repositório fica só a estrutura de pastas vazia. Baixe o dataset antes de rodar os notebooks:

**Dataset:** [Steam Games Dataset, de Martin Bustos (Kaggle, licença MIT)](https://www.kaggle.com/datasets/fronkongames/steam-games-dataset)

**Opção 1, manual:** baixe o zip pelo link acima e extraia o `games.csv` (e, se quiser, o `games.json`) em `data/raw/`.

**Opção 2, kagglehub:** precisa de `KAGGLE_USERNAME` e `KAGGLE_KEY` no `.env` (ou de uma conta Kaggle logada).

```bash
python -c "import kagglehub, shutil; shutil.copytree(kagglehub.dataset_download('fronkongames/steam-games-dataset'), 'data/raw', dirs_exist_ok=True)"
```

Depois rode os notebooks nesta ordem para gerar os dados processados:

| # | Notebook | Lê | Gera |
|---|---|---|---|
| 1 | [`exploracao.ipynb`](notebooks/exploracao.ipynb) | `data/raw/games.csv` | nada (só exploração) |
| 2 | [`preprocessamento.ipynb`](notebooks/preprocessamento.ipynb) | `data/raw/games.csv` | `data/processed/games_limpo.csv`, `data/interim/games_preprocessado.csv` |
| 3 | [`feature_engineering.ipynb`](notebooks/feature_engineering.ipynb) | `data/interim/games_preprocessado.csv` | `data/processed/games_features.csv`, `games_features_meta.json` |
| 4 | [`divisao_treino_teste.ipynb`](notebooks/divisao_treino_teste.ipynb) | `data/processed/games_features.csv` | `data/processed/treino.csv`, `teste.csv` |

> O dataset é atualizado no Kaggle com o tempo. Este projeto usou a versão com **125.855 jogos**; versões mais novas podem dar números um pouco diferentes.

<a id="pt-stack"></a>

## Stack

<div align="center">

| Categoria | Ferramentas |
|:---:|:---:|
| **Linguagem** | Python 3.11+ |
| **Dados** | pandas · numpy · kagglehub |
| **Visualização** | matplotlib · seaborn |
| **Machine Learning** | scikit-learn |
| **LLM / Agentes** | LangChain |
| **Qualidade** | ruff · loguru |
| **Ambiente** | Jupyter · Typer · python-dotenv |

</div>

<p align="right"><a href="#portugues">Voltar ao topo</a> · <a href="#english">English</a></p>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1b2838,100:66c0f4&height=100&section=footer" width="100%"/>

</div>
