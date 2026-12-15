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

## Jour 2

Cahier : `notebooks/tp/TP_J2_B.ipynb` (Partie 1 — Obligatoire, étapes 2.1.a à 2.5.b et questions de recul).
Sorties : `outputs/J2/tableau_comparatif.csv`, `outputs/J2/segments.csv`.

| Membre | Activités / étapes | Détail |
|---|---|---|
| **Yanis Helali** | 2.1 (2.1.a – 2.1.d) | Vérification du protocole (même découpage qu'au J1, test fermé), fonction `evaluer` commune (accuracy, précision, recall, F1, ROC AUC, F1 train, temps), référence naïve `Dummy`, choix de la métrique principale. |
| **Yanis Helali** | 2.2 (2.2.a – 2.2.c) | Pipelines TF-IDF + Naive Bayes, régression logistique, SVM linéaire ; tableau comparatif trié par accuracy et lecture (écart avec le Dummy, écart train / validation, temps). |
| **Yanis Helali** | 2.3 (2.3.a – 2.3.c) | Export de `tableau_comparatif.csv`, courbe de complexité sur C (0,001 à 100), diagnostic sous- / surapprentissage, C = 4 retenu. |
| **Romain Pintre** | 2.4 (2.4.a – 2.4.f) — segmentation | TF-IDF thématique + SVD (50 composantes) + normalisation, choix de k (inertie, silhouette), K-Means à k = 6, profils et termes dominants, noms uniques et actions, comparaison avec Ward (ARI 0,41), export de `segments.csv`. |
| **Romain Pintre** | 2.5 (2.5.a – 2.5.b) | Coefficients de la régression logistique (20 positifs / 20 négatifs), justification multicritère du modèle retenu. |
| **Romain Pintre** | Questions de recul (5.6) | Réponses aux 5 questions de recul du Jour 2. |
| **Commun** | Livraison | `Restart & Run All` sans erreur, vérification des valeurs de référence, relecture croisée du cahier. |

Parties 2 (C2.1, C2.2) et 3 (A2.1, A2.2), facultatives : non réalisées au Jour 2.
