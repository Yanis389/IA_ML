# Contributions — Projet B : AI-Powered Review & Customer Experience Platform

Groupe : **Yanis Helali**, **Romain Pintre**.
Les livrables sont collectifs ; ce fichier indique qui a réalisé quelles étapes (une section par jour).
Chaque membre a relu l'ensemble du cahier et sait expliquer toutes les étapes.

## Jour 1

Cahier : `notebooks/tp/TP_J1_B.ipynb` (Partie 1 — Obligatoire, étapes 1.1.a à 1.5.e et questions de recul).
Sorties : `outputs/J1/tableau_qualite.csv`, `outputs/J1/dataset_clean.csv`.

| Membre | Activités / étapes | Détail |
|---|---|---|
| **Yanis Helali** | 1.1 (1.1.a – 1.1.e) | Problématique métier : décideur, décision, question de ML, type de problème, cible, coût des erreurs, limites (polarité ≠ faux avis). |
| **Yanis Helali** | 1.4 (1.4.a – 1.4.e) | Construction de `clean`, séparation stratifiée 60/20/20 (`SEED = 42`), TF-IDF appris sur le train seul, démonstration de la fuite de données (199 358 vs 131 391 termes), export de `dataset_clean.csv`. |
| **Yanis Helali** | 1.5 (1.5.a – 1.5.e) et pipeline | Régression simple sur `daily_sales.csv`, variables `lag_7` / `roll_mean_7`, split chronologique, `evaluer`, référence naïve vs régression, piège du découpage aléatoire, pipeline TF-IDF + `LogisticRegression` vs `DummyClassifier`. |
| **Romain Pintre** | 1.2 (1.2.a – 1.2.f) | Chargement, granularité, typologie (`types_colonnes`), contrôles qualité (`controles`), longueurs par classe, tableau `qualite` exporté dans `tableau_qualite.csv`. |
| **Romain Pintre** | 1.3 (1.3.a – 1.3.f) — analyse exploratoire | Distribution de la cible, longueur des avis et exemples, `nettoyer` et piège des mots vides, termes discriminants (chi2), règle IQR, synthèse de l'exploration. |
| **Romain Pintre** | Questions de recul (4.6) | Réponses aux 5 questions de recul du Jour 1. |
| **Commun** | Livraison | `Restart & Run All` sans erreur, vérification des valeurs de référence, relecture croisée du cahier. |

Parties 2 (C1.1, C1.2) et 3 (A1.1, A1.2), facultatives : non réalisées au Jour 1.
