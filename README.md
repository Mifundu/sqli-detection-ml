<div align="center">

# Détection des injections SQL par Machine Learning

**Étude comparative · Random Forest · KNN · SVM**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)
![Domaine](https://img.shields.io/badge/Domaine-Cybersécurité-0f766e)

Un projet d’apprentissage supervisé pour distinguer les entrées légitimes des tentatives d’injection SQL et comparer trois familles de classificateurs.

**Divin MIFUNDU MABAYA** · Module Intelligence artificielle · Mini-projet académique

[Explorer le notebook](notebooks/sqli_detection_comparative.ipynb) · [Résultats](docs/resultats.md) · [Reproduire l’étude](docs/reproduction.md) · [Modèle entraîné](models/sqli_detection_model.joblib)

</div>

## Le projet en quelques chiffres

| Modèle final | Représentation | Jeu de test | F1-score SQLi |
|---|---|---:|---:|
| SVM linéaire | TF-IDF + 15 caractéristiques numériques | 6 311 observations | **99,8060 %** |

Ces chiffres proviennent des sorties enregistrées du notebook fourni. Ils n’ont pas été recalculés lors de la publication et décrivent le dataset étudié.

## Objectif

Comparer **Random Forest**, **K-Nearest Neighbors** et **Support Vector Machine**, avec deux représentations des entrées : TF-IDF seul et une représentation hybride. La sélection privilégie le F1-score de la classe malveillante, en tenant compte du rappel et du coût de calcul.

Le notebook couvre l’analyse exploratoire, la correction du CSV, les doublons et conflits d’étiquetage, la séparation des groupes, l’extraction des caractéristiques, la validation croisée et l’évaluation finale. Il contient également une démonstration Gradio.

## Méthode

```mermaid
flowchart LR
    A["SQLiV3.csv"] --> B["Nettoyage et contrôle des labels"]
    B --> C["Séparation stratifiée par groupes"]
    C --> D["TF-IDF caractères : n-grammes 2 à 4"]
    C --> E["15 caractéristiques numériques"]
    D --> F["Six pipelines · RF / KNN / SVM"]
    E --> F
    F --> G["Validation croisée à 5 plis"]
    G --> H["SVM hybride retenu"]
    H --> I["Évaluation sur le test séparé"]
```

- TF-IDF : jusqu’à **5 000 caractéristiques**, caractères de longueur 2 à 4.
- Caractéristiques numériques : longueur, chiffres, caractères spéciaux, guillemets, opérateurs, commentaires, mots-clés SQL et entropie, entre autres.
- Mise à l’échelle avec `RobustScaler` pour les branches numériques de KNN et SVM.
- Découpage et validation avec `StratifiedGroupKFold`, graine `42`, pour séparer les groupes structurels.
- Configurations initiales conservées ; aucune recherche d’hyperparamètres n’a été réalisée.

## Comparaison des modèles

Moyennes de validation croisée à cinq plis, arrondies dans le notebook. Les métriques Precision, Recall et F1 concernent la classe `1` (injection SQL).

| Configuration | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| **SVM · Hybride** | **99,72 %** | **99,90 %** | **99,34 %** | **99,62 %** |
| Random Forest · Hybride | 99,72 % | 99,92 % | 99,32 % | 99,62 % |
| Random Forest · TF-IDF | 99,65 % | 99,79 % | 99,25 % | 99,52 % |
| SVM · TF-IDF | 99,64 % | 99,95 % | 99,07 % | 99,51 % |
| KNN · Hybride | 99,60 % | 99,78 % | 99,13 % | 99,45 % |
| KNN · TF-IDF | 83,84 % | 70,49 % | 96,96 % | 81,56 % |

![Comparaison des performances initiales, extraite du notebook](assets/comparaison-modeles.png)

## Évaluation finale du SVM hybride

| Accuracy | Precision SQLi | Recall SQLi | F1-score SQLi |
|---:|---:|---:|---:|
| 99,8574 % | 99,9137 % | 99,6985 % | **99,8060 %** |

**9 erreurs sur 6 311 observations : 2 faux positifs et 7 faux négatifs.**

![Matrice de confusion du modèle final, extraite du notebook](assets/matrice-confusion.png)

Le notebook mesure environ **0,2184 ms par observation en prédiction par lot** dans son environnement d’exécution. Ce temps dépend du matériel et ne constitue pas une mesure de latence d’un service déployé.

## Explorer et reproduire

Pour consulter l’étude, ouvrir directement [le notebook sur GitHub](notebooks/sqli_detection_comparative.ipynb). Les graphiques et sorties de l’exécution d’origine sont conservés.

Pour l’exécuter :

1. Télécharger ou cloner le dépôt.
2. Ouvrir le notebook dans Google Colab, l’environnement d’origine.
3. Fournir son propre fichier `SQLiV3.csv` et adapter les chemins indiqués dans le [guide de reproduction](docs/reproduction.md).
4. Exécuter les cellules dans l’ordre jusqu’à la sauvegarde du pipeline.

Le dataset **n’est pas inclus** dans les fichiers reçus. Sa provenance exacte et sa licence restent à renseigner avant toute redistribution. Les dépendances utilisées sont listées dans [requirements.txt](requirements.txt) ; leurs versions d’origine ne sont pas connues.

## Organisation du dépôt

```text
sqli-detection-ml/
├── notebooks/       # Étude complète et sorties originales
├── models/          # Pipeline entraîné fourni
├── assets/          # Figures extraites du notebook
├── docs/            # Résultats et guide de reproduction
├── data/            # Consignes pour les données externes
├── scripts/         # Contrôle d’intégrité du dépôt
├── requirements.txt
├── SECURITY.md
└── NOTICE.md
```

## Limites et perspectives

Les performances élevées sur ce dataset ne garantissent pas la même efficacité sur du trafic réel ou sur d’autres sources. Le projet reste un prototype académique. La comparaison sur un corpus indépendant, la calibration des scores et l’optimisation des hyperparamètres sont des pistes d’amélioration.

La démonstration transforme le score SVM par une sigmoïde : **cet indicateur n’est pas une probabilité calibrée**. L’utilisation du modèle sérialisé requiert aussi les fonctions Python personnalisées définies dans le notebook ; voir le guide de reproduction.

## Auteur et droits

Projet réalisé par **Divin MIFUNDU MABAYA** — [@Mifundu](https://github.com/Mifundu).

Voir [NOTICE.md](NOTICE.md), [LICENSE](LICENSE) et [SECURITY.md](SECURITY.md).
