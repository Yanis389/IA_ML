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

## Jour 3

Cahier : `notebooks/tp/TP_J3_B.ipynb` (Partie 1 — Obligatoire, étapes 3.1.a à 3.6.b et questions de recul).
Sorties : `models/modele_optimise.joblib`, `outputs/J3/comparaison_ml_dl.csv`.

| Membre | Activités / étapes | Détail |
|---|---|---|
| **Yanis Helali** | 3.1 (3.1.a – 3.1.c) | Jeu de développement (24 000 avis), validation croisée à 5 plis de Naive Bayes, de la régression logistique et du SVM linéaire, comparaison des écarts à l'écart-type des plis. |
| **Yanis Helali** | 3.2 (3.2.a – 3.2.c) | `RandomizedSearchCV` (C = 8, 1-2 grammes, `min_df` = 3), probabilités hors-échantillon, courbes selon le seuil, règle métier : seuil 0,5 et relecture des avis ambigus. |
| **Yanis Helali** | 3.3 (3.3.a – 3.3.g) | Évaluation unique sur le test (accuracy 0,903, AUC 0,965), métriques recalculées à la main, courbes ROC, phrases difficiles, bootstrap, courbe d'apprentissage, sauvegarde de `modele_optimise.joblib`. |
| **Romain Pintre** | 3.4 (3.4.a – 3.4.e) | Entrées denses (5 000 termes), MLP Keras 5 000 – 64 – 1 (320 129 paramètres), arrêt précoce, courbes par epoch, évaluation sur la validation. |
| **Romain Pintre** | 3.5 (3.5.a – 3.5.c) | Réseau surdimensionné sans régularisation, effet de la taille de batch, diagnostic symptôme / cause / remède. |
| **Romain Pintre** | 3.6 (3.6.a – 3.6.b) | Tableau comparatif ML / DL exporté dans `comparaison_ml_dl.csv`, analyse des performances et des limites. |
| **Romain Pintre** | Questions de recul (6.7) | Réponses aux 5 questions de recul du Jour 3. |
| **Commun** | Livraison | `Restart & Run All` sans erreur, vérification des valeurs de référence, relecture croisée effectuée. |

Parties 2 (C3.1, C3.2) et 3 (A3.1, A3.2), facultatives : non réalisées au Jour 3.

## Jour 4

Dossier : `app/` (activités 4.1 à 4.6, Partie 1 — Obligatoire).
Sorties : `app/models/model.json`, `preuves_J4/`, `README.md`, `note_methodologique.pdf`.

| Membre | Activités / étapes | Détail |
|---|---|---|
| **Yanis Helali** | 4.1 (4.1.a – 4.1.f) | Script `train_model.py` : pipeline complet, métriques de test identiques au J3, sérialisation et fiche du modèle. |
| **Yanis Helali** | 4.2 (4.2.a – 4.2.c) et 4.3 (4.3.a – 4.3.b) | Contrat Pydantic, `POST /predict`, avertissements métier, codes d'erreur, recette dans `/docs`. |
| **Romain Pintre** | 4.4 (4.4.a – 4.4.d) | Interface Streamlit qui appelle l'API, gestion des erreurs, limites affichées. |
| **Romain Pintre** | 4.5 (4.5.a – 4.5.f) | 11 tests pytest, dont le test de l'interface avec l'API arrêtée. |
| **Romain Pintre** | 4.6 (4.6.a – 4.6.c) et questions de recul (7.7) | README, note méthodologique, réflexion MLOps. |
| **Commun** | Livraison | Tests et lancement vérifiés. |

Parties 2 (C4.1 à C4.3) et 3 (A4.1 à A4.3), facultatives : non réalisées au Jour 4.
