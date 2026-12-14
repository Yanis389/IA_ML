# Kit projet B — AI-Powered Review & Customer Experience Platform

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
