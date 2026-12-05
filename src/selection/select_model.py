
import json
import re
import time
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from sklearn.base import clone
from sklearn.model_selection import StratifiedKFold, cross_validate

RAIZ = Path(__file__).resolve().parents[2]
PROCESSED_DIR = RAIZ / "data" / "processed"
TREINO_PATH = PROCESSED_DIR / "treino.csv"
META_PATH = PROCESSED_DIR / "games_features_meta.json"
MODELS_DIR = RAIZ / "src" / "models"
CAMPEAO_DIR = MODELS_DIR / "modelo_campeao"
RELATORIO_PATH = RAIZ / "reports" / "selecao_modelos.csv"
PADRAO_CAMPEAO = re.compile(r"modelocampeao(\d+)\.joblib")

SEMENTE = 42
N_FOLDS = 3
METRICAS = ["roc_auc", "f1", "accuracy", "precision", "recall"]
METRICA = "roc_auc"   # métrica que decide o campeão


def versao(arquivo: Path) -> int:
    return int(PADRAO_CAMPEAO.fullmatch(arquivo.name).group(1))


def campeao_atual() -> Path | None:
    campeoes = list(CAMPEAO_DIR.glob("modelocampeao*.joblib"))
    if len(campeoes) > 1:
        raise SystemExit(f"Mais de um modelo em {CAMPEAO_DIR.relative_to(RAIZ)}: {campeoes}")
    return campeoes[0] if campeoes else None


def proxima_versao() -> int:
    """Maior versão já usada (campeão atual ou anteriores em src/models/) + 1."""
    usados = [
        versao(a)
        for pasta in (CAMPEAO_DIR, MODELS_DIR)
        for a in pasta.glob("modelocampeao*.joblib")
        if PADRAO_CAMPEAO.fullmatch(a.name)
    ]
    return max(usados, default=0) + 1


def candidatos() -> dict[str, Path]:
    lista = {a.stem: a for a in sorted(PROCESSED_DIR.glob("base_*.joblib"))}
    lista |= {a.stem: a for a in sorted(MODELS_DIR.glob("otimizado_*.joblib"))}
    if (atual := campeao_atual()) is not None:
        lista[atual.stem] = atual
    return lista


def main() -> None:
    lista = candidatos()
    if not lista:
        raise SystemExit("Nenhum candidato. Rode antes: src/training/train.py e src/otimization/optimize.py")

    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    treino = pd.read_csv(TREINO_PATH)
    X = treino[meta["features"]]
    y = treino[meta["alvo_classificacao"]]
    folds = StratifiedKFold(n_splits=N_FOLDS, shuffle=True, random_state=SEMENTE)
    print(f"Avaliando {len(lista)} candidatos com validação cruzada ({N_FOLDS} folds) no treino\n")

    salvos, linhas = {}, []
    for nome, arquivo in lista.items():
        salvos[nome] = joblib.load(arquivo)
        inicio = time.perf_counter()
        notas = cross_validate(clone(salvos[nome]["modelo"]), X, y, cv=folds, scoring=METRICAS)
        linha = {"candidato": nome, "arquivo": str(arquivo.relative_to(RAIZ))}
        for m in METRICAS:
            linha[m] = notas[f"test_{m}"].mean()
        linha[f"{METRICA}_desvio"] = notas[f"test_{METRICA}"].std()
        linhas.append(linha)
        print(f"{nome:32s} {METRICA} = {linha[METRICA]:.4f}  ({time.perf_counter() - inicio:.0f}s)")

    atual = campeao_atual()
    tabela = pd.DataFrame(linhas).set_index("candidato")
    # o campeão é uma cópia de um dos candidatos: em empate, ele fica (evita promover o mesmo modelo de novo)
    tabela["_atual"] = atual is not None and tabela.index == atual.stem
    tabela = tabela.sort_values([METRICA, "_atual"], ascending=False).drop(columns="_atual")
    print("\n" + tabela.drop(columns="arquivo").round(4).to_string())

    vencedor = tabela.index[0]
    if atual is not None and vencedor == atual.stem:
        print(f"\nO campeão atual continua o melhor: {atual.name}. Nada foi alterado.")
        destino = atual
    else:
        CAMPEAO_DIR.mkdir(parents=True, exist_ok=True)
        if atual is not None:
            atual.replace(MODELS_DIR / atual.name)
            print(f"\nCampeão anterior {atual.name} saiu de modelo_campeao/ e ficou em src/models/")
        n = proxima_versao()
        destino = CAMPEAO_DIR / f"modelocampeao{n}.joblib"
        joblib.dump({
            **salvos[vencedor],
            "nome": salvos[vencedor].get("nome", vencedor),
            "origem": vencedor,
            "versao": n,
            "metrica": METRICA,
            "cv_selecao": tabela.loc[vencedor, METRICAS].to_dict(),
            "promovido_em": datetime.now().isoformat(timespec="seconds"),
        }, destino)
        print(f"\nNovo campeão: {vencedor} ({METRICA} = {tabela.loc[vencedor, METRICA]:.4f})")

    tabela.insert(0, "campeao", tabela.index == vencedor)
    RELATORIO_PATH.parent.mkdir(parents=True, exist_ok=True)
    tabela.to_csv(RELATORIO_PATH)
    print(f"Campeão: {destino.relative_to(RAIZ)}")
    print(f"Salvo: {RELATORIO_PATH.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
