"""
Entraînement et sérialisation du modèle de production (Jour 4, activité 4.1).

Usage (depuis le dossier app/, environnement activé) :
    python train_model.py
Produit :
    models/model.joblib   le Pipeline COMPLET (préparation + modèle) : l'API lui donne des données BRUTES
    models/model.json     la fiche du modèle (version, données, métriques de test, seuil...)
"""
from __future__ import annotations

import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split

from api.features import nettoyer

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in [HERE, *HERE.parents] if (p / "data" / "processed").is_dir())
DATA = ROOT / "data" / "processed"
MODELS = HERE / "models"
SEED = 42
MODEL_VERSION = "1.0.0"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def main() -> None:
    # 4.1.a — Charger les données. Texte BRUT : le nettoyage est fait DANS le pipeline.
    fichier = DATA / "projet_B" / "amazon_reviews_30k.csv"
    donnees = pd.read_csv(fichier)
    X = donnees["title"].fillna("") + ". " + donnees["content"].fillna("")
    y = donnees["label"]

    # 4.1.b — Même découpage qu'au J1 et au J3 (60 / 20 / 20 stratifié, graine 42).
    X_temp, X_test, y_temp, y_test = train_test_split(X, y, test_size=0.20, stratify=y, random_state=SEED)
    X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=0.25, stratify=y_temp, random_state=SEED)
    X_dev = pd.concat([X_train, X_val])
    y_dev = pd.concat([y_train, y_val])

    # 4.1.c — Pipeline complet : hyperparamètres (3.2.a) et seuil (3.2.c) choisis hors-échantillon au J3.
    modele = Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=nettoyer, ngram_range=(1, 2), min_df=3, sublinear_tf=True)),
        ("model", LogisticRegression(C=8, max_iter=2000)),
    ])
    seuil = 0.5

    # 4.1.d — Entraînement sur le développement, une évaluation sur le test (doit égaler le J3, 3.3.b).
    modele.fit(X_dev, y_dev)
    proba = modele.predict_proba(X_test)[:, 1]
    pred = (proba >= seuil).astype(int)
    metriques = {nom: round(float(valeur), 4) for nom, valeur in {
        "accuracy": accuracy_score(y_test, pred),
        "precision": precision_score(y_test, pred),
        "recall": recall_score(y_test, pred),
        "f1": f1_score(y_test, pred),
        "roc_auc": roc_auc_score(y_test, proba),
    }.items()}
    print("Métriques de test :", metriques)

    # 4.1.e — Sérialiser le pipeline complet et écrire la fiche du modèle.
    MODELS.mkdir(exist_ok=True)
    joblib.dump(modele, MODELS / "model.joblib", compress=3)
    fiche = {
        "model_name": "TF-IDF (1-2 grammes) + régression logistique",
        "model_version": MODEL_VERSION,
        "created_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python_version": platform.python_version(),
        "scikit_learn_version": sklearn.__version__,
        "random_state": SEED,
        "training_data": fichier.relative_to(ROOT).as_posix(),
        "training_data_sha256": sha256(fichier),
        "features": ["text (texte brut anglais : titre et contenu de l'avis)"],
        "decision_threshold": seuil,
        "test_metrics": metriques,
        "limits": [
            "classe la polarité : ne détecte pas les faux avis",
            "anglais uniquement, pas de classe neutre (avis 3 étoiles absents)",
            "négations complexes et ironie mal comprises",
        ],
    }
    (MODELS / "model.json").write_text(json.dumps(fiche, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Écrit : models/model.joblib et models/model.json")


if __name__ == "__main__":
    main()
