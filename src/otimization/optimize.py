

import importlib.util
import json
import sys
import time
from pathlib import Path

import joblib
import pandas as pd
from scipy.stats import loguniform, randint
from sklearn.base import clone
from sklearn.model_selection import (
    GridSearchCV,
    RandomizedSearchCV,
    StratifiedKFold,
    cross_val_score,
)

RAIZ = Path(__file__).resolve().parents[2]
PROCESSED_DIR = RAIZ / "data" / "processed"
TREINO_PATH = PROCESSED_DIR / "treino.csv"
META_PATH = PROCESSED_DIR / "games_features_meta.json"
MODELS_DIR = RAIZ / "src" / "models"
REPORTS_DIR = RAIZ / "reports" / "otimizacao"

SEMENTE = 42
METRICA = "roc_auc"   # mesma métrica usada em src/selection/ para escolher o modelo final
N_FOLDS = 3
N_ITER = 10           # combinações sorteadas no RandomizedSearchCV

# Os nomes dos parâmetros têm o prefixo do passo do Pipeline ("modelo__")
BUSCAS = {
    "regressao_logistica": {
        "tipo": "grid",
        "parametros": {
            "modelo__C": [0.01, 0.1, 1, 10],
            "modelo__class_weight": [None, "balanced"],
        },
    },
    "random_forest": {
        "tipo": "random",
        "parametros": {
            "modelo__n_estimators": [150, 300],
            "modelo__max_depth": [None, 20, 40],
            "modelo__min_samples_leaf": [1, 3, 5, 10],
            "modelo__max_features": ["sqrt", "log2"],
        },
    },
    "gradient_boosting": {
        "tipo": "random",
        "parametros": {
            "modelo__learning_rate": loguniform(0.02, 0.3),
            "modelo__max_iter": [200, 400],
            "modelo__max_leaf_nodes": [15, 31, 63],
            "modelo__min_samples_leaf": randint(20, 200),
            "modelo__l2_regularization": loguniform(1e-3, 10),
        },
    },
}


def criar_busca(estimador, config: dict, folds):
    comum = {"scoring": METRICA, "cv": folds, "refit": True, "verbose": 1}
    if config["tipo"] == "grid":
        return GridSearchCV(estimador, config["parametros"], n_jobs=-1, **comum)
    # random forest e boosting já usam todos os núcleos em cada fit
    return RandomizedSearchCV(
        estimador, config["parametros"], n_iter=N_ITER, random_state=SEMENTE, n_jobs=1, **comum
    )


def main(nomes: list[str]) -> None:
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    treino = pd.read_csv(TREINO_PATH)
    X = treino[meta["features"]]
    y = treino[meta["alvo_classificacao"]]
    folds = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=SEMENTE)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    for nome in nomes:
        config = BUSCAS[nome]
        base = joblib.load(PROCESSED_DIR / f"base_{nome}.joblib")["modelo"]
        print(f"\n=== {nome} ({config['tipo']}) ===")

        inicio = time.perf_counter()
        nota_base = cross_val_score(clone(base), X, y, scoring=METRICA, cv=folds, n_jobs=1)
        busca = criar_busca(clone(base), config, folds).fit(X, y)
        melhor = busca.cv_results_["std_test_score"][busca.best_index_]

        resultados = pd.DataFrame(busca.cv_results_).sort_values("rank_test_score")
        resultados.to_csv(REPORTS_DIR / f"{nome}_cv.csv", index=False)

        caminho = MODELS_DIR / f"otimizado_{nome}.joblib"
        joblib.dump({
            "modelo": busca.best_estimator_,
            "features": meta["features"],
            "alvo": meta["alvo_classificacao"],
            "busca": type(busca).__name__,
            "metrica": METRICA,
            "melhores_parametros": busca.best_params_,
            "cv_base_media": float(nota_base.mean()),
            "cv_media": float(busca.best_score_),
            "cv_desvio": float(melhor),
            "n_combinacoes": len(resultados),
        }, caminho)

        print(f"{METRICA} base:       {nota_base.mean():.4f}")
        print(f"{METRICA} otimizado:  {busca.best_score_:.4f} (± {melhor:.4f})")
        print(f"Melhores parâmetros: {busca.best_params_}")
        print(f"Tempo: {time.perf_counter() - inicio:.0f}s -> {caminho.relative_to(RAIZ)}")

    promover_campeao()


def promover_campeao() -> None:
    """Roda a seleção (src/selection/select_model.py): o melhor candidato vira
    src/models/modelo_campeao/modelocampeaoN.joblib."""
    spec = importlib.util.spec_from_file_location("select_model", RAIZ / "src" / "selection" / "select_model.py")
    select_model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(select_model)
    print("\n=== Seleção do modelo campeão ===")
    select_model.main()


if __name__ == "__main__":
    escolhidos = sys.argv[1:] or list(BUSCAS)
    desconhecidos = set(escolhidos) - set(BUSCAS)
    if desconhecidos:
        raise SystemExit(f"Modelos desconhecidos: {desconhecidos}. Opções: {list(BUSCAS)}")
    main(escolhidos)
