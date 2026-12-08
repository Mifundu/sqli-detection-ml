# Sécurité

Ce projet est un prototype académique de classification. Les métriques du corpus étudié ne constituent pas une garantie de protection d’une application. La détection par apprentissage automatique complète les mesures applicatives telles que les requêtes paramétrées et les contrôles d’accès.

Les chaînes d’exemple sont analysées comme du texte. Aucun test ne nécessite de les exécuter contre une base de données réelle.

Charger uniquement des fichiers `joblib` provenant d’une source de confiance : la désérialisation peut exécuter du code Python. Le modèle de ce dépôt est conservé tel que fourni ; les empreintes servent à contrôler son intégrité, pas à prouver l’innocuité de sa désérialisation.

Ne pas publier de secrets ni de données de production dans les exemples ou sorties du notebook. Pour signaler une divulgation accidentelle, utiliser les moyens de contact du profil de l’auteur sans recopier le secret dans une issue publique.
