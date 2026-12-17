"""
API REST de prédiction — Jour 4, activités 4.2 et 4.3.

Lancement (depuis le dossier app/, après python train_model.py) :
    uvicorn api.main:app --reload
Documentation interactive : http://127.0.0.1:8000/docs
"""
from __future__ import annotations

import json
import logging
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from .features import nettoyer
from .schemas import PredictionInput, PredictionOutput

BASE = Path(__file__).resolve().parents[1]
MODEL_PATH = BASE / "models" / "model.joblib"
META_PATH = BASE / "models" / "model.json"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s — %(message)s")
log = logging.getLogger("api")

app = FastAPI(title="API — polarité d'un avis client (projet B)", version="1.0.0")

# Le modèle est chargé UNE fois au démarrage ; s'il est absent, l'API démarre quand même (/health le signale).
model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None
meta = json.loads(META_PATH.read_text(encoding="utf-8")) if META_PATH.exists() else {"model_version": "absent"}


@app.get("/health")
def health() -> dict:
    """Fourni : état du service."""
    return {"status": "ok", "model_loaded": model is not None, "model_version": meta.get("model_version")}


# 4.3.a — Gestion des erreurs
def modele_disponible() -> None:
    """503 tant que le modèle n'est pas chargé."""
    if model is None:
        raise HTTPException(status_code=503, detail="Modèle non chargé : lancez d'abord python train_model.py")


@app.exception_handler(Exception)
def erreur_interne(request: Request, exc: Exception) -> JSONResponse:
    """500 générique : la trace reste dans les journaux du serveur, jamais chez le client."""
    log.exception("Erreur interne sur %s %s", request.method, request.url.path, exc_info=exc)
    return JSONResponse(status_code=500, content={"detail": "Erreur interne du service"})


@app.post("/predict", response_model=PredictionOutput)
def predict(payload: PredictionInput) -> PredictionOutput:
    modele_disponible()
    mots = nettoyer(payload.text).split()
    if not any(c.isalpha() for mot in mots for c in mot):      # règle métier : rien à analyser
        raise HTTPException(status_code=400, detail="Aucun mot exploitable : saisissez un avis en anglais")

    # 4.2.b — le pipeline reçoit le texte brut et fait lui-même le nettoyage
    proba = float(model.predict_proba([payload.text])[0, 1])
    seuil = meta.get("decision_threshold", 0.5)

    # 4.2.c — avertissements métier
    avertissements = []
    if len(mots) < 4:
        avertissements.append("Texte de moins de 4 mots : prédiction peu fiable")
    if 0.4 <= proba <= 0.6:
        avertissements.append("Avis ambigu (probabilité entre 0,4 et 0,6) : à relire")

    return PredictionOutput(
        sentiment="positive" if proba >= seuil else "negative",
        positive_probability=round(proba, 4),
        model_version=meta.get("model_version", "absent"),
        warnings=avertissements,
    )
