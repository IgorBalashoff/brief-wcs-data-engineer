# Note d'analyse — Ventes d'une PME

## 1. Objectif

L'objectif de cette analyse est d'évaluer les performances commerciales de l'entreprise à partir des données de ventes, des produits et des magasins.

## 2. Périmètre des données

L'analyse porte sur :

- 7 magasins
- 5 produits
- 30 transactions
- 122 unités vendues
- Période étudiée : du 27 mai au 25 juin 2023

## 3. Chiffre d'affaires global

Le chiffre d'affaires total calculé est de **5 268,78 €**.

Ce résultat est obtenu en multipliant les quantités vendues par les prix des produits, puis en additionnant les montants.

## 4. Analyse par produit

Le Produit D génère le chiffre d'affaires le plus élevé avec **1 679,79 €**.

Il est suivi par :

- Produit E : 1 399,65 €
- Produit A : 1 199,76 €
- Produit B : 539,73 €
- Produit C : 449,85 €

Le Produit D représente le principal contributeur au chiffre d'affaires.

## 5. Analyse géographique

Lyon présente le chiffre d'affaires le plus élevé avec **1 059,79 €**.

Marseille arrive en deuxième position avec 1 009,73 €.

Les autres villes sont :

- Bordeaux : 829,81 €
- Paris : 799,80 €
- Nantes : 739,83 €
- Strasbourg : 579,89 €
- Lille : 249,93 €

## 6. Qualité et fiabilité des données

Les contrôles réalisés montrent :

- La présence des trois fichiers CSV.
- La correspondance des références produits et magasins.
- L'importation des 30 transactions.
- L'absence de doublons lors du premier import.
- L'absence de nouvelles transactions lors du deuxième import.

Le pipeline ETL a été exécuté avec succès en environnement local et dans Docker.

## 7. Limites de l'analyse

Deux limites sont identifiées :

1. Le fichier des magasins contient une colonne `Ville`, mais aucune colonne `Région`. L'analyse géographique est donc réalisée par ville.
2. Le fichier des ventes ne contient pas de prix historique. Le chiffre d'affaires est calculé à partir du prix actuel présent dans le fichier des produits.

## 8. Conclusion

Le projet démontre la mise en place d'un pipeline ETL fonctionnel utilisant Python, SQLite, SQL et Docker.

L'analyse permet d'identifier le produit et la ville qui contribuent le plus au chiffre d'affaires.

Le Produit D et la ville de Lyon présentent les meilleures performances commerciales sur la période étudiée.