"""
Interface Streamlit — Jour 4, activité 4.4.

L'interface NE charge PAS le modèle : elle APPELLE l'API (séparation front / back).
Lancement (depuis app/, l'API étant démarrée dans un autre terminal) :
    streamlit run webapp/app.py
Variable d'environnement : API_URL (défaut http://127.0.0.1:8000)
"""
from __future__ import annotations

import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")
TIMEOUT = 10

st.set_page_config(page_title="Sentiment des avis", page_icon="💬")
st.title("Polarité d'un avis client")


def appeler_api(methode: str, chemin: str, donnees: dict | None = None):
    """Appel HTTP avec messages d'erreur compréhensibles (4.4.c). Retourne None en cas d'échec."""
    try:
        r = requests.request(methode, f"{API_URL}{chemin}", json=donnees, timeout=TIMEOUT)
    except requests.exceptions.RequestException:
        st.error(f"API injoignable à l'adresse {API_URL}. Lancez-la depuis app/ : uvicorn api.main:app --reload")
        return None
    if r.status_code == 422:
        refus = [f"- {'.'.join(str(p) for p in e['loc'][1:]) or 'requête'} : {e['msg']}" for e in r.json()["detail"]]
        st.error("Saisie refusée par l'API :\n" + "\n".join(refus))
        return None
    if r.status_code >= 400:
        try:
            detail = r.json().get("detail", r.text)
        except ValueError:
            detail = r.text
        st.error(f"Erreur {r.status_code} : {detail}")
        return None
    return r.json()


with st.sidebar:
    etat = appeler_api("GET", "/health")
    if etat:
        st.success(f"API joignable — modèle chargé : {etat['model_loaded']} (version {etat['model_version']})")

# 4.4.d — limites du modèle, toujours visibles
st.info("Ce modèle classe la polarité ; il ne détecte pas les faux avis. Avis en anglais uniquement.")

# 4.4.a — saisie
texte = st.text_area("Avis client (en anglais)",
                     value="Great product, works exactly as described. Fast delivery.",
                     height=150)
donnees = {"text": texte}

# 4.4.b — prédiction
if st.button("Prédire", type="primary"):
    resultat = appeler_api("POST", "/predict", donnees)
    if resultat:
        gauche, droite = st.columns(2)
        gauche.metric("Sentiment", "Positif" if resultat["sentiment"] == "positive" else "Négatif")
        droite.metric("Probabilité « positif »", f"{resultat['positive_probability']:.0%}")
        for message in resultat["warnings"]:
            st.warning(message)
        st.caption(f"Version du modèle : {resultat['model_version']}")
