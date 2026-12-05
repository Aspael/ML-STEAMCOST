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
- [Architecture: how each stage works](#en-architecture)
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
| **Outputs** | Candidates in `src/models/`, champion in `src/models/modelo_campeao/` |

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

<a id="en-architecture"></a>

## Architecture: how each stage works

The project has two parts. **Notebooks** (`notebooks/`) explore and prepare the data. **Scripts** (`src/`)
train, tune, select and evaluate the model. Each stage reads the previous stage's file and writes a new one,
so any stage can be rerun on its own.

```mermaid
flowchart TD
    RAW[("data/raw/games.csv<br/>125,855 games")] --> EXP["1. exploracao.ipynb<br/>EDA, no output"]
    RAW --> PRE["2. preprocessamento.ipynb<br/>cleaning + target"]
    PRE --> INT[("data/interim/<br/>games_preprocessado.csv")]
    INT --> FE["3. feature_engineering.ipynb<br/>145 features"]
    FE --> FEAT[("data/processed/<br/>games_features.csv + meta.json")]
    FEAT --> DIV["4. divisao_treino_teste.ipynb<br/>stratified 80/20"]
    DIV --> TR[("treino.csv<br/>44,615 games")]
    DIV --> TE[("teste.csv<br/>11,154 games")]
    TR --> TRAIN["5. src/training/train.py<br/>base models"]
    TRAIN --> BASE[("base_*.joblib")]
    BASE --> OPT["6. src/otimization/optimize.py<br/>Grid/RandomizedSearchCV"]
    OPT --> OTM[("otimizado_*.joblib")]
    OPT -->|"runs automatically"| SEL["7. src/selection/select_model.py<br/>cross-validation, ROC AUC"]
    BASE --> SEL
    OTM --> SEL
    SEL --> CAMP[("modelo_campeao/<br/>modelocampeaoN.joblib")]
    CAMP --> EVAL["8. src/evaluate/evaluate.py<br/>predict only"]
    TE --> EVAL
    EVAL --> REP[("reports/metricas_teste.csv")]

    style CAMP fill:#3fb950,color:#fff
    style TE fill:#d29922,color:#fff
```

| # | Stage | CRISP-DM | Reads | Writes |
|---|---|---|---|---|
| 1 | `notebooks/exploracao.ipynb` | Data Understanding | `data/raw/games.csv` | nothing (findings in `docs/insights-exploracao.md`) |
| 2 | `notebooks/preprocessamento.ipynb` | Preparation (cleaning) | `data/raw/games.csv` | `data/processed/games_limpo.csv`, `data/interim/games_preprocessado.csv` |
| 3 | `notebooks/feature_engineering.ipynb` | Preparation (features) | `games_preprocessado.csv` | `games_features.csv`, `games_features_meta.json` |
| 4 | `notebooks/divisao_treino_teste.ipynb` | Preparation → Modeling | `games_features.csv` | `treino.csv`, `teste.csv` |
| 5 | `src/training/train.py` | Modeling | `treino.csv` | `data/processed/base_<model>.joblib` |
| 6 | `src/otimization/optimize.py` | Modeling (tuning) | `treino.csv`, `base_*.joblib` | `src/models/otimizado_<model>.joblib`, `reports/otimizacao/<model>_cv.csv` |
| 7 | `src/selection/select_model.py` | Modeling (selection) | `treino.csv`, all candidates | `src/models/modelo_campeao/modelocampeaoN.joblib`, `reports/selecao_modelos.csv` |
| 8 | `src/evaluate/evaluate.py` | Evaluation | `teste.csv`, champion | `reports/metricas_teste.csv` |

<details>
<summary><b>1. Exploration</b>: understand the raw data</summary>

Reads the raw CSV and looks at structure, duplicates, nulls (including disguised ones such as `[]` and `0`), types,
outliers and the target distribution. It changes nothing: everything it finds becomes a to-do item for preprocessing.

</details>

<details>
<summary><b>2. Preprocessing</b>: clean, filter and create the target</summary>

- Fixes the header (`Discount` and `DLC count` came merged) and renames columns to `snake_case`.
- Drops columns with no information (`movies`, `score_rank`, `user_score`, ...).
- Turns disguised gaps into `NaN`, converts dates, owner ranges and language/genre/tag lists.
- Normalizes developer and publisher names (different spellings of the same company).
- Computes developer/publisher experience on the **full** catalog, before filtering.
- Filters: missing name, demos/playtests/betas, software-only genres and games with **fewer than 10 reviews**
  (125,855 → 55,769 games).
- Creates the target: `positive_ratio = positive / (positive + negative)` and `bem_avaliado = positive_ratio >= 0.8`.

</details>

<details>
<summary><b>3. Feature engineering</b>: build the model inputs</summary>

Builds **145 numeric features** known *before* launch: price, release date, platforms, languages, store page,
company experience, and multi-hot genres, categories and the top 50 tags. Everything that only exists after
launch (owners, reviews, playtime, Metacritic, CCU) is left out to avoid **data leakage**. The feature list and
targets are saved in `games_features_meta.json`, which every script reads.

</details>

<details>
<summary><b>4. Train/test split</b>: hold data aside</summary>

Stratified 80/20 split by `bem_avaliado` (53.6% positive in both). Nothing is fitted here: scaling happens inside
each model's `Pipeline`. From here on, `teste.csv` is used **only** in the final evaluation.

</details>

<details>
<summary><b>5. Training</b>: base models</summary>

Fits three `Pipeline`s with default parameters on the training set: Logistic Regression (with `StandardScaler`),
Random Forest and `HistGradientBoostingClassifier`. They are the baseline that tuning has to beat.

</details>

<details>
<summary><b>6. Tuning</b>: search for better hyperparameters</summary>

For each model: `GridSearchCV` (logistic regression) or `RandomizedSearchCV` (random forest and boosting),
3 stratified folds, `roc_auc` metric. It saves the best estimator as `otimizado_<model>.joblib` and the full results
in `reports/otimizacao/`. At the end it **runs the selection automatically**. You can tune only some models:
`python src/otimization/optimize.py regressao_logistica`.

</details>

<details>
<summary><b>7. Selection</b>: choose the champion</summary>

Compares every candidate (base, tuned and the current champion) with the same cross-validation on the
**training set only**, and the best ROC AUC wins. The winner is copied to `src/models/modelo_campeao/modelocampeaoN.joblib`:

- `N` is the version: each new champion gets the next number (`modelocampeao1`, `modelocampeao2`, ...).
- The folder holds **only one** champion. The previous one is moved to `src/models/`.
- If the current champion stays the best (ties included), nothing changes.

</details>

<details>
<summary><b>8. Evaluation</b>: final test</summary>

Loads the champion and only calls `predict` on `teste.csv` (no fit). It prints the classification report and
compares with the other models as reference only: the choice was already made without looking at the test set.

</details>

**Using the champion model:**

```python
import joblib
import pandas as pd

salvo = joblib.load("src/models/modelo_campeao/modelocampeao1.joblib")
dados = pd.read_csv("data/processed/teste.csv")
prob = salvo["modelo"].predict_proba(dados[salvo["features"]])[:, 1]   # chance of being well reviewed
```

The `.joblib` file is a dictionary: `modelo` (full fitted pipeline), `features`, `alvo`, `origem` (which candidate won),
`versao`, `cv_selecao` (cross-validation metrics) and `promovido_em`. It is also attached to the GitHub releases.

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
├── notebooks          <- Exploration, preprocessing, features, split (CRISP-DM 2-3)
├── pyproject.toml     <- Project and tooling configuration (ruff)
├── references         <- Data dictionaries and supporting material
├── reports            <- Generated reports (HTML, PDF...)       (CRISP-DM 5)
│   ├── figures        <- Charts used in the reports
│   └── otimizacao     <- Hyperparameter search results
├── requirements.txt   <- Environment dependencies
└── src
    ├── training       <- train.py: base models                  (CRISP-DM 4)
    ├── otimization    <- optimize.py: hyperparameter tuning     (CRISP-DM 4)
    ├── selection      <- select_model.py: picks the champion    (CRISP-DM 4)
    ├── evaluate       <- evaluate.py: final test                (CRISP-DM 5)
    └── models         <- otimizado_*.joblib and previous champions
        └── modelo_campeao <- current champion: modelocampeaoN.joblib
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

Then train, tune (selection runs at the end) and evaluate:

```bash
.venv/Scripts/python src/training/train.py
.venv/Scripts/python src/otimization/optimize.py
.venv/Scripts/python src/evaluate/evaluate.py
```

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
- [Arquitetura: como cada etapa funciona](#pt-arquitetura)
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
| **Saídas** | Candidatos em `src/models/`, campeão em `src/models/modelo_campeao/` |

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

<a id="pt-arquitetura"></a>

## Arquitetura: como cada etapa funciona

O projeto tem duas partes. Os **notebooks** (`notebooks/`) exploram e preparam os dados. Os **scripts** (`src/`)
treinam, otimizam, selecionam e avaliam o modelo. Cada etapa lê o arquivo da anterior e grava um novo,
então dá para rodar qualquer etapa de novo sem refazer as outras.

```mermaid
flowchart TD
    RAW[("data/raw/games.csv<br/>125.855 jogos")] --> EXP["1. exploracao.ipynb<br/>EDA, não grava nada"]
    RAW --> PRE["2. preprocessamento.ipynb<br/>limpeza + alvo"]
    PRE --> INT[("data/interim/<br/>games_preprocessado.csv")]
    INT --> FE["3. feature_engineering.ipynb<br/>145 variáveis"]
    FE --> FEAT[("data/processed/<br/>games_features.csv + meta.json")]
    FEAT --> DIV["4. divisao_treino_teste.ipynb<br/>80/20 estratificado"]
    DIV --> TR[("treino.csv<br/>44.615 jogos")]
    DIV --> TE[("teste.csv<br/>11.154 jogos")]
    TR --> TRAIN["5. src/training/train.py<br/>modelos base"]
    TRAIN --> BASE[("base_*.joblib")]
    BASE --> OPT["6. src/otimization/optimize.py<br/>Grid/RandomizedSearchCV"]
    OPT --> OTM[("otimizado_*.joblib")]
    OPT -->|"roda sozinho"| SEL["7. src/selection/select_model.py<br/>validação cruzada, ROC AUC"]
    BASE --> SEL
    OTM --> SEL
    SEL --> CAMP[("modelo_campeao/<br/>modelocampeaoN.joblib")]
    CAMP --> EVAL["8. src/evaluate/evaluate.py<br/>só predict"]
    TE --> EVAL
    EVAL --> REP[("reports/metricas_teste.csv")]

    style CAMP fill:#3fb950,color:#fff
    style TE fill:#d29922,color:#fff
```

| # | Etapa | CRISP-DM | Lê | Gera |
|---|---|---|---|---|
| 1 | `notebooks/exploracao.ipynb` | Entendimento dos Dados | `data/raw/games.csv` | nada (achados em `docs/insights-exploracao.md`) |
| 2 | `notebooks/preprocessamento.ipynb` | Preparação (limpeza) | `data/raw/games.csv` | `data/processed/games_limpo.csv`, `data/interim/games_preprocessado.csv` |
| 3 | `notebooks/feature_engineering.ipynb` | Preparação (variáveis) | `games_preprocessado.csv` | `games_features.csv`, `games_features_meta.json` |
| 4 | `notebooks/divisao_treino_teste.ipynb` | Preparação → Modelagem | `games_features.csv` | `treino.csv`, `teste.csv` |
| 5 | `src/training/train.py` | Modelagem | `treino.csv` | `data/processed/base_<modelo>.joblib` |
| 6 | `src/otimization/optimize.py` | Modelagem (ajuste) | `treino.csv`, `base_*.joblib` | `src/models/otimizado_<modelo>.joblib`, `reports/otimizacao/<modelo>_cv.csv` |
| 7 | `src/selection/select_model.py` | Modelagem (seleção) | `treino.csv`, todos os candidatos | `src/models/modelo_campeao/modelocampeaoN.joblib`, `reports/selecao_modelos.csv` |
| 8 | `src/evaluate/evaluate.py` | Avaliação | `teste.csv`, campeão | `reports/metricas_teste.csv` |

<details>
<summary><b>1. Exploração</b>: entender os dados brutos</summary>

Lê o CSV bruto e analisa estrutura, duplicatas, nulos (inclusive os disfarçados, como `[]` e `0`), tipos,
outliers e a distribuição do alvo. Não altera nada: tudo o que encontra vira tarefa para o pré-processamento.

</details>

<details>
<summary><b>2. Pré-processamento</b>: limpar, filtrar e criar o alvo</summary>

- Corrige o cabeçalho (`Discount` e `DLC count` vinham juntos) e passa os nomes para `snake_case`.
- Remove colunas sem informação (`movies`, `score_rank`, `user_score`...).
- Transforma ausentes disfarçados em `NaN` e converte datas, faixas de donos e listas de idiomas, gêneros e tags.
- Padroniza nomes de desenvolvedores e publicadoras (grafias diferentes da mesma empresa).
- Calcula a experiência do desenvolvedor/publicadora sobre o catálogo **inteiro**, antes de filtrar.
- Filtros: nome ausente, demos/playtests/betas, jogos só com gêneros de software e jogos com **menos de 10 reviews**
  (125.855 → 55.769 jogos).
- Cria o alvo: `positive_ratio = positive / (positive + negative)` e `bem_avaliado = positive_ratio >= 0,8`.

</details>

<details>
<summary><b>3. Engenharia de variáveis</b>: montar as entradas do modelo</summary>

Cria **145 variáveis numéricas** conhecidas *antes* do lançamento: preço, data de lançamento, plataformas, idiomas,
página da loja, experiência da empresa e multi-hot de gêneros, categorias e das 50 tags mais comuns. Tudo o que só
existe depois do lançamento (donos, reviews, playtime, Metacritic, CCU) fica de fora para evitar **data leakage**.
A lista de variáveis e os alvos ficam em `games_features_meta.json`, que todos os scripts leem.

</details>

<details>
<summary><b>4. Divisão treino/teste</b>: separar dados para a prova final</summary>

Divisão 80/20 estratificada por `bem_avaliado` (53,6% positivos nos dois conjuntos). Nada é ajustado aqui: a escala
fica dentro do `Pipeline` de cada modelo. Daqui em diante o `teste.csv` só é usado na avaliação final.

</details>

<details>
<summary><b>5. Treinamento</b>: modelos base</summary>

Faz o fit de três `Pipeline`s com parâmetros padrão no treino: Regressão Logística (com `StandardScaler`),
Random Forest e `HistGradientBoostingClassifier`. Eles são a referência que a otimização precisa superar.

</details>

<details>
<summary><b>6. Otimização</b>: procurar hiperparâmetros melhores</summary>

Para cada modelo: `GridSearchCV` (regressão logística) ou `RandomizedSearchCV` (random forest e boosting),
3 folds estratificados, métrica `roc_auc`. Salva o melhor estimador como `otimizado_<modelo>.joblib` e os resultados
completos em `reports/otimizacao/`. No fim, **roda a seleção automaticamente**. Dá para otimizar só alguns modelos:
`python src/otimization/optimize.py regressao_logistica`.

</details>

<details>
<summary><b>7. Seleção</b>: escolher o campeão</summary>

Compara todos os candidatos (base, otimizados e o campeão atual) com a mesma validação cruzada, **só no treino**,
e vence o maior ROC AUC. O vencedor é copiado para `src/models/modelo_campeao/modelocampeaoN.joblib`:

- `N` é a versão: cada novo campeão recebe o próximo número (`modelocampeao1`, `modelocampeao2`...).
- A pasta guarda **só um** campeão. O anterior é movido para `src/models/`.
- Se o campeão atual continuar o melhor (inclusive em empate), nada muda.

</details>

<details>
<summary><b>8. Avaliação</b>: prova final</summary>

Carrega o campeão e só faz `predict` no `teste.csv` (nenhum fit). Mostra o relatório de classificação e compara com
os outros modelos apenas como referência: a escolha já foi feita sem olhar o teste.

</details>

**Como usar o modelo campeão:**

```python
import joblib
import pandas as pd

salvo = joblib.load("src/models/modelo_campeao/modelocampeao1.joblib")
dados = pd.read_csv("data/processed/teste.csv")
prob = salvo["modelo"].predict_proba(dados[salvo["features"]])[:, 1]   # chance de ser bem avaliado
```

O `.joblib` é um dicionário: `modelo` (pipeline completo já treinado), `features`, `alvo`, `origem` (qual candidato
venceu), `versao`, `cv_selecao` (métricas da validação cruzada) e `promovido_em`. Ele também fica anexado nas releases do GitHub.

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
├── notebooks          <- Exploração, limpeza, variáveis, divisão (CRISP-DM 2-3)
├── pyproject.toml     <- Configuração do projeto e ferramentas (ruff)
├── references         <- Dicionários de dados e materiais de apoio
├── reports            <- Relatórios gerados (HTML, PDF...)      (CRISP-DM 5)
│   ├── figures        <- Gráficos usados nos relatórios
│   └── otimizacao     <- Resultados da busca de hiperparâmetros
├── requirements.txt   <- Dependências do ambiente
└── src
    ├── training       <- train.py: modelos base                 (CRISP-DM 4)
    ├── otimization    <- optimize.py: ajuste de hiperparâmetros (CRISP-DM 4)
    ├── selection      <- select_model.py: escolhe o campeão     (CRISP-DM 4)
    ├── evaluate       <- evaluate.py: prova final               (CRISP-DM 5)
    └── models         <- otimizado_*.joblib e campeões anteriores
        └── modelo_campeao <- campeão atual: modelocampeaoN.joblib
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

Depois treine, otimize (a seleção roda no fim) e avalie:

```bash
.venv/Scripts/python src/training/train.py
.venv/Scripts/python src/otimization/optimize.py
.venv/Scripts/python src/evaluate/evaluate.py
```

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
