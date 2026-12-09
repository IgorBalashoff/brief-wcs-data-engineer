# Note d'analyse – Projet Data Engineer WCS

## 1. Contexte et objectif

Ce projet consiste à mettre en place un pipeline ETL permettant de collecter, intégrer, stocker et analyser des données commerciales provenant de trois fichiers CSV hébergés sur Google Sheets :

- `magasins.csv` : informations sur les magasins ;
- `produits.csv` : catalogue des produits, prix et stocks ;
- `ventes.csv` : historique des ventes.

L'objectif est d'automatiser le traitement des données et de produire des indicateurs permettant d'analyser l'activité commerciale.

## 2. Données utilisées

Les données sources comprennent :

| Fichier | Nombre de lignes | Informations principales |
|---|---:|---|
| magasins.csv | 7 | Identifiant, ville, nombre de salariés |
| produits.csv | 5 | Référence, nom, prix, stock |
| ventes.csv | 30 | Date, produit, quantité, magasin |

La période couverte par les ventes va du 27 mai 2023 au 25 juin 2023.

Les fichiers sources ne contiennent pas de colonne `Région`. Une correspondance entre les villes et les régions administratives françaises a donc été ajoutée dans le script Python afin de permettre une analyse régionale.

## 3. Méthodologie

Le traitement repose sur un pipeline ETL automatisé.

### 3.1 Extraction

Les trois fichiers CSV sont téléchargés directement depuis Google Sheets à l'aide de requêtes HTTP en Python avec la bibliothèque `Requests`.

### 3.2 Transformation

Les données sont lues et préparées avant leur insertion dans la base de données.

Les principales opérations sont :

- lecture et traitement des fichiers CSV ;
- association des magasins à leur région ;
- calcul d'une empreinte SHA-256 pour chaque vente ;
- identification des ventes déjà présentes dans la base.

### 3.3 Chargement

Les données sont intégrées dans une base SQLite comprenant les tables :

- `magasins` ;
- `produits` ;
- `ventes` ;
- `resultats_analyse`.

La contrainte d'unicité sur l'empreinte SHA-256 permet d'éviter l'importation de ventes en double.

### 3.4 Analyse SQL

Après le chargement, le fichier `analysis.sql` est exécuté automatiquement.

Les résultats sont enregistrés dans la table `resultats_analyse`.

## 4. Résultats de l'analyse

### 4.1 Chiffre d'affaires total

Le chiffre d'affaires calculé sur l'ensemble des ventes est de :

5 268,78 €

La formule utilisée est :

`SUM(quantite * prix)`

### 4.2 Chiffre d'affaires par produit

| Produit | Chiffre d'affaires |
|---|---:|
| Produit D | 1 679,79 € |
| Produit E | 1 399,65 € |
| Produit A | 1 199,76 € |
| Produit B | 539,73 € |
| Produit C | 449,85 € |
| Total | 5 268,78 € |

Le produit D génère le chiffre d'affaires le plus élevé, avec 1 679,79 €. Il est suivi des produits E et A.

Les produits D, E et A représentent ensemble environ 81,3 % du chiffre d'affaires total.

### 4.3 Chiffre d'affaires par région

| Région | Chiffre d'affaires |
|---|---:|
| Auvergne-Rhône-Alpes | 1 059,79 € |
| Provence-Alpes-Côte d'Azur | 1 009,73 € |
| Nouvelle-Aquitaine | 829,81 € |
| Île-de-France | 799,80 € |
| Pays de la Loire | 739,83 € |
| Grand Est | 579,89 € |
| Hauts-de-France | 249,93 € |
| Total | 5 268,78 € |

Les régions Auvergne-Rhône-Alpes et Provence-Alpes-Côte d'Azur présentent les chiffres d'affaires les plus élevés dans le jeu de données étudié.

Les Hauts-de-France enregistrent le chiffre d'affaires le plus faible.

## 5. Contrôles et validation technique

Plusieurs contrôles ont été réalisés après l'exécution du pipeline.

| Contrôle | Résultat |
|---|---:|
| Nombre de magasins | 7 |
| Nombre de produits | 5 |
| Nombre de ventes | 30 |
| Résultats d'analyse enregistrés | 13 |
| Erreurs de clés étrangères | 0 |

Le pipeline a également été exécuté plusieurs fois afin de vérifier son comportement.

Lors de la deuxième exécution :

- 0 nouvelle vente importée ;
- 30 ventes identifiées comme déjà présentes ;
- aucun doublon supplémentaire créé ;
- les résultats des analyses SQL ont été recalculés correctement.

Ces tests confirment le caractère répétable du traitement et le bon fonctionnement de la déduplication.

## 6. Interprétation et enseignements

L'analyse met en évidence plusieurs tendances :

- Le chiffre d'affaires est principalement porté par trois produits : D, E et A.
- Les régions Auvergne-Rhône-Alpes et Provence-Alpes-Côte d'Azur arrivent en tête du chiffre d'affaires.
- Les écarts entre les régions peuvent constituer une piste pour approfondir l'analyse commerciale.

Ces résultats décrivent uniquement le jeu de données fourni. Ils ne permettent pas, à eux seuls, de conclure sur la performance globale ou durable des magasins.

## 7. Limites de l'analyse

Certaines limites doivent être prises en compte dans l'interprétation des résultats.

Absence d'historique des prix

Le fichier des ventes ne contient pas le prix appliqué au moment de chaque transaction. Le chiffre d'affaires est donc calculé à partir du prix actuellement présent dans la table `produits`.

Les montants obtenus constituent une estimation basée sur les prix disponibles, et non une reconstitution garantie du chiffre d'affaires historique.

Enrichissement géographique

Les régions ont été ajoutées à partir d'une correspondance entre les villes et les régions françaises dans le script Python. Cette information n'est pas présente dans les fichiers sources.

Taille et période du jeu de données

L'analyse repose sur 30 ventes et couvre une période d'environ un mois. Les résultats doivent donc être interprétés avec prudence et ne permettent pas d'établir des tendances annuelles.

## 8. Conclusion

Ce projet a permis de concevoir et de tester un pipeline ETL automatisé avec Python, Docker, Docker Compose et SQLite.

La solution assure la collecte des données depuis Google Sheets, leur transformation, leur stockage, la déduplication des ventes et l'exécution automatique des analyses SQL.

Les contrôles réalisés confirment la cohérence des données chargées et la répétabilité du pipeline.

Ce travail met en pratique plusieurs compétences essentielles du métier de Data Engineer : ingestion de données, transformation, modélisation relationnelle, automatisation, conteneurisation, SQL et contrôle de la qualité des données.