# Preuves du Jour 4

Captures réalisées avec l'API et la WebApp lancées dans un conteneur Docker (Python 3.11).

| Fichier | Étape | Ce qu'on voit |
|---|---|---|
| `01_docs_requete_valide_200.png` | 4.3.b | L'exemple envoyé depuis `/docs` : **200**, `positive`, probabilité 0,9991, aucun avertissement. |
| `02_docs_texte_trop_court_422.png` | 4.3.b | `"ok"` (2 caractères) : **422** `string_too_short`, le contrat impose 3 caractères au moins. |
| `03_docs_champ_manquant_422.png` | 4.3.b | Corps vide : **422** `missing` sur `text`. |
| `04_docs_champ_en_trop_422.png` | 4.3.b | Champ `label` ajouté : **422** `extra_forbidden`, aucun champ inconnu n'est ignoré en silence. |
| `05_webapp_prediction.png` | 4.4.b | L'interface affiche le sentiment, la probabilité, la version du modèle et ses limites. |
| `06_webapp_api_arretee.png` | 4.4.c | API arrêtée : message clair avec l'adresse et la commande de lancement, sans plantage. |
| `pytest.txt` | 4.5 | Sortie de `pytest -v` : 11 tests passés. |
