"""Treinamento (CRISP-DM: Modelagem).

Lê data/processed/treino.csv, faz o fit dos modelos base (parâmetros padrão) e salva em
data/processed/base_<nome>.joblib. Eles servem de ponto de partida para src/otimization/.
O teste.csv não é lido aqui: ele fica só para src/evaluate/evaluate.py.

Uso (na raiz do projeto):
    .venv/Scripts/python src/training/train.py
"""

import json
import time
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

RAIZ = Path(__file__).resolve().parents[2]
PROCESSED_DIR = RAIZ / "data" / "processed"
TREINO_PATH = PROCESSED_DIR / "treino.csv"
META_PATH = PROCESSED_DIR / "games_features_meta.json"

SEMENTE = 42


def criar_modelos() -> dict[str, Pipeline]:
    """Modelos a comparar. A escala fica dentro do Pipeline: é ajustada só no treino."""
    return {
        "regressao_logistica": Pipeline([
            ("escala", StandardScaler()),
            ("modelo", LogisticRegression(max_iter=2000, random_state=SEMENTE)),
        ]),
        "random_forest": Pipeline([
            ("modelo", RandomForestClassifier(
                n_estimators=300, min_samples_leaf=5, n_jobs=-1, random_state=SEMENTE,
            )),
        ]),
        "gradient_boosting": Pipeline([
            ("modelo", HistGradientBoostingClassifier(random_state=SEMENTE)),
        ]),
    }


def main() -> None:
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    treino = pd.read_csv(TREINO_PATH)
    X = treino[meta["features"]]
    y = treino[meta["alvo_classificacao"]]
    print(f"Treino: {X.shape[0]:,} linhas x {X.shape[1]} variáveis | alvo: {y.name}")

    for nome, modelo in criar_modelos().items():
        inicio = time.perf_counter()
        modelo.fit(X, y)
        caminho = PROCESSED_DIR / f"base_{nome}.joblib"
        joblib.dump({"modelo": modelo, "features": meta["features"],
                     "alvo": meta["alvo_classificacao"]}, caminho)
        print(f"{nome:20s} fit em {time.perf_counter() - inicio:5.1f}s -> {caminho.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
