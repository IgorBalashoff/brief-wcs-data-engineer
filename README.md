# Analyse des ventes d'une PME

## 1. Présentation du projet

Ce projet consiste à concevoir et développer un pipeline ETL (Extract, Transform, Load) permettant de collecter, structurer, stocker et analyser les données commerciales d'une PME.

L'objectif est de centraliser les données provenant de plusieurs fichiers CSV dans une base de données relationnelle afin de produire des indicateurs de performance commerciale.

Sources de données :
- `magasins.csv` : informations sur les magasins et leurs villes.
- `produits.csv` : références, prix et stocks des produits.
- `ventes.csv` : historique des transactions commerciales.

## 2. Architecture technique

| Technologie | Utilisation |
|---|---|
| Python | Extraction, transformation et chargement des données |
| SQLite | Stockage des données relationnelles |
| SQL | Requêtes et calcul des indicateurs commerciaux |
| Docker | Conteneurisation de l'application |
| Docker Compose | Configuration et orchestration du service |

## 3. Structure du projet

```text
Brief-WCS/
├── data/
│   ├── magasins.csv
│   ├── produits.csv
│   ├── ventes.csv
│   └── ventes.db (générée à l'exécution)
├── python/
│   ├── main.py
│   └── requirements.txt
├── sql/
│   ├── schema.sql
│   └── analysis.sql
├── Dockerfile
├── docker-compose.yml
├── architecture.md
├── NOTE_ANALYSE.md
├── .gitignore
└── README.md
```

## 4. Pipeline ETL

Le pipeline ETL est développé en Python et comprend les étapes suivantes :

1. Extraction : vérification et lecture des trois fichiers CSV.
2. Création de la base de données : initialisation de SQLite.
3. Structuration : création des tables et des relations entre les données.
4. Transformation et chargement : importation des magasins et des produits.
5. Chargement des ventes : intégration des transactions dans la base.
6. Contrôle qualité : détection des doublons et prévention des imports répétitifs.

Le pipeline garantit une exécution reproductible sans réimporter les transactions déjà présentes.

## 5. Résultats de l'analyse

L'analyse porte sur les données commerciales suivantes :

- 7 magasins
- 5 produits
- 30 ventes
- 122 unités vendues

### Chiffre d'affaires global

5 268,78 €

### Chiffre d'affaires par produit

| Produit | Chiffre d'affaires |
|---|---:|
| Produit D | 1 679,79 € |
| Produit E | 1 399,65 € |
| Produit A | 1 199,76 € |
| Produit B | 539,73 € |
| Produit C | 449,85 € |

Le Produit D représente la première contribution au chiffre d'affaires, suivi des Produits E et A.

### Chiffre d'affaires par ville

| Ville | Chiffre d'affaires |
|---|---:|
| Lyon | 1 059,79 € |
| Marseille | 1 009,73 € |
| Bordeaux | 829,81 € |
| Paris | 799,80 € |
| Nantes | 739,83 € |
| Strasbourg | 579,89 € |
| Lille | 249,93 € |

Lyon et Marseille enregistrent les chiffres d'affaires les plus élevés.

## 6. Exécution du projet avec Docker

Construire l'image et lancer le pipeline :

```bash
docker compose up --build
```

Pour arrêter les conteneurs :

```bash
docker compose down
```

La base SQLite est conservée dans le dossier `data/` grâce au volume Docker configuré dans `docker-compose.yml`.

## 7. Tests et contrôle qualité

Le pipeline a été exécuté et testé avec succès.

Résultats des tests :

- 7 magasins importés.
- 5 produits importés.
- 30 ventes importées lors de la première exécution.
- 30 doublons ignorés lors de la seconde exécution.
- Vérification des tables et des données dans SQLite.
- Exécution réussie du pipeline dans un conteneur Docker.

Ces tests confirment le bon fonctionnement du processus d'importation et la prévention des doublons.

## 8. Limites et perspectives d'amélioration

### Limites des données sources

- Le fichier des magasins contient une colonne `Ville`, mais aucune colonne `Région`. L'analyse géographique est donc limitée à l'échelle des villes.
- Le fichier des ventes ne contient pas de prix de vente historique. Le chiffre d'affaires est calculé à partir du prix présent dans la table des produits.

### Perspectives d'évolution

- Développer des visualisations interactives avec Power BI ou Looker Studio.
- Automatiser l'exécution périodique du pipeline.
- Ajouter des contrôles de qualité des données plus avancés.
- Étendre l'analyse avec de nouveaux indicateurs commerciaux.

---

Projet réalisé dans le cadre d'un parcours de formation Data Engineer – Wild Code School.
