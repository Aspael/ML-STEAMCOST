"""Avaliação (CRISP-DM: Avaliação).

Carrega o modelo campeão (src/models/modelo_campeao/modelocampeaoN.joblib), faz o predict em data/processed/teste.csv
e mostra as métricas. Nenhum fit acontece aqui.

Para comparação, avalia também os modelos otimizados (src/models/) e os base (data/processed/). Eles servem só
de referência: a escolha do campeão já foi feita em src/selection/, sem olhar o teste.

Uso (na raiz do projeto, depois de src/selection/select_model.py):
    .venv/Scripts/python src/evaluate/evaluate.py
"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)

RAIZ = Path(__file__).resolve().parents[2]
PROCESSED_DIR = RAIZ / "data" / "processed"
TESTE_PATH = PROCESSED_DIR / "teste.csv"
MODELS_DIR = RAIZ / "src" / "models"
CAMPEAO_DIR = MODELS_DIR / "modelo_campeao"
METRICAS_PATH = RAIZ / "reports" / "metricas_teste.csv"


def main() -> None:
    campeoes = list(CAMPEAO_DIR.glob("modelocampeao*.joblib"))
    if len(campeoes) != 1:
        raise SystemExit(f"Esperado 1 modelo em {CAMPEAO_DIR.relative_to(RAIZ)}, achei {len(campeoes)}. "
                         "Rode antes: src/selection/select_model.py")
    CAMPEAO_PATH = campeoes[0]
    final = joblib.load(CAMPEAO_PATH)
    arquivos = {f"CAMPEAO {CAMPEAO_PATH.stem} ({final['nome']})": CAMPEAO_PATH}
    arquivos |= {a.stem: a for a in sorted(MODELS_DIR.glob("otimizado_*.joblib"))}
    arquivos |= {a.stem: a for a in sorted(PROCESSED_DIR.glob("base_*.joblib"))}

    teste = pd.read_csv(TESTE_PATH)
    print(f"Teste: {len(teste):,} linhas\n")

    linhas = []
    for nome, arquivo in arquivos.items():
        salvo = joblib.load(arquivo)
        modelo = salvo["modelo"]
        X = teste[salvo["features"]]
        y = teste[salvo["alvo"]]

        y_pred = modelo.predict(X)
        y_prob = modelo.predict_proba(X)[:, 1]

        linhas.append({
            "modelo": nome,
            "accuracy": accuracy_score(y, y_pred),
            "precision": precision_score(y, y_pred),
            "recall": recall_score(y, y_pred),
            "f1": f1_score(y, y_pred),
            "roc_auc": roc_auc_score(y, y_prob),
        })
        if arquivo == CAMPEAO_PATH:
            print(f"=== Modelo campeão: {CAMPEAO_PATH.name} ({final['nome']}) ===")
            print(classification_report(y, y_pred, digits=3))

    metricas = pd.DataFrame(linhas).set_index("modelo")
    print("Comparação no teste (só referência; a escolha foi feita na validação cruzada):")
    print(metricas.round(3).to_string())

    METRICAS_PATH.parent.mkdir(parents=True, exist_ok=True)
    metricas.to_csv(METRICAS_PATH)
    print(f"\nSalvo: {METRICAS_PATH.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
