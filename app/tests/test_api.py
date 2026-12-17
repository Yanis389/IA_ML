"""
Tests automatisés de l'API — Jour 4, activité 4.5.

Lancement (depuis app/, après python train_model.py) :
    pytest -q
TestClient appelle l'API sans lancer de serveur.
"""
from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from api.main import app, model

client = TestClient(app)
avec_modele = pytest.mark.skipif(model is None, reason="modèle absent : lancez python train_model.py")

EXEMPLE = {"text": "Great product, works exactly as described. Fast delivery."}


def test_health():
    """Fourni."""
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


# 4.5.a — prédiction valide
@avec_modele
def test_prediction_valide():
    r = client.post("/predict", json=EXEMPLE)
    assert r.status_code == 200
    corps = r.json()
    assert set(corps) == {"sentiment", "positive_probability", "model_version", "warnings"}
    assert corps["sentiment"] in {"positive", "negative"}
    assert 0.0 <= corps["positive_probability"] <= 1.0


# 4.5.b — valeurs hors bornes
@pytest.mark.parametrize("texte", ["ok", "a" * 5001, "     "], ids=["trop_court", "trop_long", "espaces"])
def test_hors_bornes(texte):
    assert client.post("/predict", json={"text": texte}).status_code == 422


# 4.5.c — champ manquant
def test_champ_manquant():
    r = client.post("/predict", json={})
    assert r.status_code == 422
    assert r.json()["detail"][0]["type"] == "missing"


# 4.5.d — champ en trop
def test_champ_en_trop():
    r = client.post("/predict", json={**EXEMPLE, "label": 1})
    assert r.status_code == 422
    assert r.json()["detail"][0]["type"] == "extra_forbidden"


# 4.5.e — cohérence métier
@avec_modele
@pytest.mark.parametrize("texte, attendu", [
    ("Excellent book, I loved every page. Highly recommended!", "positive"),
    ("Terrible quality, it broke after one day. A complete waste of money.", "negative"),
])
def test_coherence_metier(texte, attendu):
    assert client.post("/predict", json={"text": texte}).json()["sentiment"] == attendu


@avec_modele
def test_avertissement_texte_un_mot():
    r = client.post("/predict", json={"text": "Great"})
    assert r.status_code == 200
    assert any("peu fiable" in a for a in r.json()["warnings"])
