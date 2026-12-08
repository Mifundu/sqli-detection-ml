# Guide de reproduction

## Fichiers de référence

Le [notebook](../notebooks/sqli_detection_comparative.ipynb) et le [modèle](../models/sqli_detection_model.joblib) sont des copies exactes des fichiers fournis. Leurs empreintes sont enregistrées dans [provenance.json](provenance.json). Les figures du README ont été extraites des sorties du notebook, sans recalcul.

## Environnement

L’étude a été réalisée sous Google Colab. Les fichiers fournis ne précisent pas les versions exactes de Python et des bibliothèques. `requirements.txt` constitue une liste de dépendances, pas un environnement verrouillé ni une garantie de compatibilité du modèle sérialisé.

Pour explorer les cellules hors Colab :

```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# Linux/macOS : source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab notebooks/sqli_detection_comparative.ipynb
```

## Données attendues

Le notebook utilise `SQLiV3.csv`, avec une colonne textuelle `Sentence` et une cible `Label` : `0` pour légitime et `1` pour injection SQL. Le CSV original présente également des colonnes supplémentaires non nommées et des lignes décalées ; le notebook contient une étape de reconstruction.

Le fichier source n’a pas été fourni pour la publication. Sa provenance, sa version et ses conditions d’utilisation doivent être identifiées par la personne qui reproduit l’étude. Aucun téléchargement de dataset n’est automatisé.

## Exécuter dans Colab

1. Importer le notebook dans Colab.
2. Importer `SQLiV3.csv` dans l’espace de travail.
3. Adapter **les deux références** à `/SQLiV3.csv` (chargement Pandas et lecture via `csv.reader`). Un fichier importé dans Colab se trouve généralement sous `/content/SQLiV3.csv`.
4. Exécuter les cellules dans l’ordre. La validation des six pipelines peut prendre plusieurs minutes.
5. Le pipeline final est entraîné sur `X_train`, puis évalué sur `X_test`. Le commentaire « toutes les données disponibles » de la cellule d’entraînement désigne en pratique les 24 590 observations de l’ensemble d’entraînement.
6. La sauvegarde écrit `/content/sqli_detection_model.joblib`. La cellule ultérieure de rechargement vise `/sqli_detection_model.joblib` : remplacer ce dernier chemin par celui du fichier réellement utilisé.
7. La dernière cellule monte Google Drive. Elle est facultative pour l’étude.

## Réutiliser le pipeline fourni

La sérialisation `joblib` référence une fonction personnalisée `numerical_transform`, définie dans le contexte du notebook. Le chargement ne suffit donc pas à rendre l’objet autonome.

Dans une session de notebook de confiance :

1. Exécuter la cellule qui définit `sql_keywords`, `keyword_pattern`, `shannon_entropy`, `extract_features` et `numerical_transform` (la cellule de préparation juste avant le rechargement du modèle).
2. Adapter le chemin puis charger le fichier :

```python
import joblib
final_model = joblib.load("/content/sqli_detection_model.joblib")
print(final_model.predict(["Bonjour"]))
```

Le notebook fourni contient la sortie `[0]` pour cet exemple. Cette prédiction n’a pas été réexécutée pendant la publication. En cas d’incompatibilité scikit-learn, réentraîner le pipeline dans l’environnement cible au lieu de supposer que le fichier est portable entre versions.

## Démonstration Gradio

Les dernières sections définissent une interface Gradio pour analyser une entrée. L’indicateur obtenu via `expit(decision_function(...))` n’est pas une probabilité calibrée. La sortie d’origine contient également un avertissement Gradio 6 sur le déplacement du paramètre `theme` vers `launch()` ; une adaptation peut être nécessaire selon la version installée.

Hors Colab, ignorer ou adapter `google.colab.files.download`, `drive.mount`, les commandes `!pip` et les chemins absolus Colab. Le dépôt ne fournit pas de service Web déployé.

## Contrôle du contenu publié

```bash
python scripts/check_repository.py
```

Ce contrôle vérifie les liens Markdown locaux, les empreintes des deux fichiers originaux, les signatures PNG et la structure minimale du notebook. Il n’exécute ni l’entraînement ni les prédictions et ne valide pas les performances du modèle.
