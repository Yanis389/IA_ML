# Polarité des avis clients — Projet B

Module Intelligence Artificielle — Machine Learning (IPSSI). Auteurs : **Yanis Helali** et **Romain Pintre**.

## Objectif et limites

Estimer si un avis client en anglais est **positif ou négatif**, avec une probabilité, pour que le service client traite en priorité les avis négatifs. Le modèle retenu est un TF-IDF (1-2 grammes) suivi d'une régression logistique, servi par une API FastAPI et une interface Streamlit.

Ce que le modèle **ne fait pas** :
- il ne détecte pas les faux avis ;
- il ne traite que l'anglais et n'a pas de classe neutre (les avis 3 étoiles sont absents des données) ;
- il comprend mal les doubles négations et l'ironie (« not bad at all » est classé négatif) ;
- il ne remplace pas la réponse humaine au client.

## Structure du dépôt

```text
notebooks/tp/        cahiers J1 à J3, exécutés
outputs/J1 J2 J3/    tableaux, segments et comparaisons produits par les cahiers
models/              modele_optimise.joblib (J3)
app/                 train_model.py, api/, webapp/, tests/, models/model.json (J4)
preuves_J4/          captures commentées et sortie pytest
note_methodologique.pdf
CONTRIBUTIONS.md
```

## Installation

Python 3.11. Les données ne sont pas versionnées : voir [Données et sources](#données-et-sources).

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Linux / macOS : `python3.11 -m venv .venv && source .venv/bin/activate`.

## Lancement

Toutes les commandes se lancent depuis `app/`, dans cet ordre.

```bash
cd app
python train_model.py              # 1. entraîne et écrit models/model.joblib + models/model.json
uvicorn api.main:app --reload      # 2. API : http://127.0.0.1:8000/docs
streamlit run webapp/app.py        # 3. interface (second terminal) : http://localhost:8501
pytest -q                          # 4. tests (11 attendus)
```

`model.joblib` n'est pas fourni par le dépôt : lancez l'étape 1 avant les autres.

## Exemple d'appel

```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" \
     -d '{"text": "Great product, works exactly as described. Fast delivery."}'
```

Réponse :

```json
{"sentiment": "positive", "positive_probability": 0.9991, "model_version": "1.0.0", "warnings": []}
```

| Code | Cas |
|---|---|
| 200 | prédiction (avec avertissements si le texte fait moins de 4 mots ou si l'avis est ambigu) |
| 400 | aucun mot exploitable (par exemple `"!!!???"`) |
| 422 | contrat non respecté : texte de moins de 3 ou de plus de 5 000 caractères, champ manquant ou en trop |
| 503 | modèle absent |
| 500 | erreur interne (message générique, détail dans les journaux du serveur) |

## Performances sur le test (6 000 avis, ouvert une seule fois)

| Accuracy | Precision | Recall | F1 | ROC AUC |
|---|---|---|---|---|
| 0,9028 | 0,9073 | 0,8973 | 0,9023 | 0,9653 |

Intervalle de confiance à 95 % de l'accuracy (bootstrap) : [0,895 ; 0,910]. Un classement au hasard obtient 0,500.

---

## Contenu du kit

Module **Intelligence Artificielle — Machine Learning** (4 jours).

**Toutes les consignes, dans l'ordre, sont dans `TP_PROJET_B_MACHINE_LEARNING.pdf`** (installation, données,
Jour 1 à Jour 4, étapes détaillées, résultats attendus, livrables, tests, évaluation).
Le code s'écrit dans les **cahiers de TP** (`notebooks/tp/`) puis dans `app/` : chaque cellule ou `TODO`
porte le même numéro d'étape que le document de TP. Le support de cours (slides) est dans `1_COURS_SLIDES/`.

```text
3_PROJET_B_REVIEWS/
├── TP_PROJET_B_MACHINE_LEARNING.pdf   ← document unique de TP (à suivre dans l'ordre)
├── requirements.txt                    ← dépendances (Python 3.11)
├── data/processed/                     ← données prêtes à l'emploi
├── data/samples/                       ← petits extraits pour tester
├── data/dictionnaires/                 ← dictionnaires de données
├── notebooks/tp/                       ← VOS CAHIERS : TP_J1_B, TP_J2_B, TP_J3_B (étapes numérotées, à rendre)
├── notebooks/cours/                    ← 01 à 10 : démonstrations du cours (à lire et exécuter, rien à rendre)
├── app/                                ← Jour 4 : squelette API FastAPI + WebApp Streamlit + tests (TODO 4.x.y)
├── models/  outputs/                   ← dossiers de travail (remplis par vos notebooks)
```

Démarrage :
```bash
python3.11 -m venv .venv && source .venv/bin/activate     # Windows : py -3.11 -m venv .venv ; .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab                                               # lancer depuis CE dossier
```

## Données et sources

**Le dossier `data/` n'est pas versionné** : il est volontairement exclu du dépôt Git (voir `.gitignore`) en raison de son volume (plus de 10 Mo pour le seul corpus d'avis).

**Provenance :** les fichiers de données ont été **fournis directement par le formateur (professeur) dans le kit pédagogique IPSSI** (`3_PROJET_B_REVIEWS/data/`). Ils ne sont pas produits par ce dépôt.

Pour exécuter les notebooks, placez les fichiers localement selon cette arborescence (chemins relatifs à la racine `3_PROJET_B_REVIEWS/`, tels que lus par `notebooks/tp/TP_J1_B.ipynb`) :

```text
data/
└── processed/
    ├── projet_B/
    │   └── amazon_reviews_30k.csv   ← échantillon pédagogique de 30 000 avis préparé par le formateur
    │                                  à partir du dataset Hugging Face `fancyzhx/amazon_polarity`
    │                                  (licence Apache 2.0)
    └── projet_C/
        └── daily_sales.csv          ← agrégat journalier du dataset *UCI Online Retail*, construit et
                                       fourni par le formateur pour les exercices de régression du Jour 1
```
