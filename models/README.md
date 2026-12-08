# Pipeline entraîné

`sqli_detection_model.joblib` est le fichier fourni, conservé sans modification (80 143 octets).

Le notebook décrit un SVM linéaire hybride avec TF-IDF et 15 caractéristiques numériques. Le modèle dépend d’une fonction Python personnalisée définie dans le notebook, ainsi que de versions compatibles des dépendances. Voir [le guide de chargement](../docs/reproduction.md).

La publication ne charge pas le fichier et ne recalcule pas ses prédictions. Son intégrité est contrôlée par SHA-256. Charger uniquement des fichiers joblib de confiance : leur désérialisation peut exécuter du code.
