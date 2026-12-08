# Résultats enregistrés

Source : sorties du [notebook fourni](../notebooks/sqli_detection_comparative.ipynb). La publication n’a pas réexécuté les expériences.

## Protocole

- Dataset initial : 30 919 observations.
- Reconstruction du CSV : 30 918 observations conservées.
- Nettoyage des doublons et des conflits d’étiquetage, analyse des similarités et création de groupes structurels dans le notebook.
- Ensemble d’entraînement final : 24 590 observations ; test : 6 311 observations.
- Découpage stratifié par groupes ; validation croisée à cinq plis sur l’entraînement, avec les mêmes plis pour les six configurations.
- Représentation hybride finale : 5 000 variables TF-IDF et 15 variables numériques, soit 5 015 caractéristiques.
- SVM : `LinearSVC(C=1.0, max_iter=10000, random_state=42)`.
- Aucune optimisation des hyperparamètres ; les configurations initiales sont conservées.

La sélection exploratoire de 10 caractéristiques numériques ne correspond pas au pipeline final : celui-ci en utilise bien 15.

## Validation croisée

| Configuration | Accuracy | Precision | Recall | F1 | Écart-type F1 |
|---|---:|---:|---:|---:|---:|
| SVM - Hybride | 0,9972 | 0,9990 | 0,9934 | 0,9962 | 0,0007 |
| Random Forest - Hybride | 0,9972 | 0,9992 | 0,9932 | 0,9962 | 0,0008 |
| Random Forest - TF-IDF | 0,9965 | 0,9979 | 0,9925 | 0,9952 | 0,0006 |
| SVM - TF-IDF | 0,9964 | 0,9995 | 0,9907 | 0,9951 | 0,0011 |
| KNN - Hybride | 0,9960 | 0,9978 | 0,9913 | 0,9945 | 0,0007 |
| KNN - TF-IDF | 0,8384 | 0,7049 | 0,9696 | 0,8156 | 0,0165 |

Valeurs arrondies à quatre décimales, telles qu’affichées dans la cellule de synthèse. Les deux meilleurs F1 semblent identiques à cette précision ; le notebook retient le SVM hybride pour son compromis entre qualité et coût de calcul.

## Test final

| Mesure | Valeur |
|---|---:|
| Accuracy | 0,998574 |
| Precision SQLi | 0,999137 |
| Recall SQLi | 0,996985 |
| F1-score SQLi | 0,998060 |
| Vrais négatifs | 3 987 |
| Faux positifs | 2 |
| Faux négatifs | 7 |
| Vrais positifs | 2 315 |
| Temps total de prédiction du lot | 1,378380 s |
| Temps moyen par observation du lot | 0,218409 ms |

Ces résultats évaluent la généralisation au sein du corpus étudié. Un corpus indépendant et du trafic représentatif seraient nécessaires pour apprécier l’utilisation opérationnelle. Le notebook annonce des tests de robustesse dans sa démarche initiale, mais les résultats publiés ici portent sur la validation croisée et le jeu de test présentés.
