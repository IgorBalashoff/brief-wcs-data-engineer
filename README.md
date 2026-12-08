# Analyse des ventes d'une PME

## 1. Présentation du projet

Ce projet consiste à développer un pipeline ETL permettant de charger, stocker et analyser les données commerciales d'une PME.

Les données proviennent de trois fichiers CSV :
- `magasins.csv`
- `produits.csv`
- `ventes.csv`

## 2. Architecture technique

- Python : extraction, transformation et chargement des données.
- SQLite : stockage des données et des résultats d'analyse.
- SQL : analyse des ventes et calcul des indicateurs.
- Docker : conteneurisation de l'application.
- Docker Compose : orchestration du service.

## 3. Structure du projet

```text
Brief-WCS/
├── data/
│   ├── magasins.csv
│   ├── produits.csv
│   ├── ventes.csv
│   └── ventes.db
├── python/
│   ├── main.py
│   └── requirements.txt
├── sql/
│   ├── schema.sql
│   └── analysis.sql
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## 4. Pipeline ETL

Le pipeline réalise les opérations suivantes :

1. Vérification de la présence des fichiers CSV.
2. Création de la base de données SQLite.
3. Création des tables et des relations.
4. Importation des magasins et des produits.
5. Importation des ventes.
6. Détection des doublons et prévention des imports répétitifs.

## 5. Résultats de l'analyse

- Chiffre d'affaires total : 5 268,78 €
- Nombre de ventes : 30
- Quantité totale vendue : 122

### Chiffre d'affaires par produit

| Produit | Chiffre d'affaires |
|---|---:|
| Produit D | 1 679,79 € |
| Produit E | 1 399,65 € |
| Produit A | 1 199,76 € |
| Produit B | 539,73 € |
| Produit C | 449,85 € |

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

## 6. Exécution du projet

Lancer le pipeline avec Docker Compose :

```bash
docker compose up --build
```

La base SQLite est conservée dans le dossier `data/` grâce au montage du volume Docker.

## 7. Contrôle qualité

Le pipeline a été testé avec succès.

- 7 magasins importés.
- 5 produits importés.
- 30 ventes importées.
- 30 doublons ignorés lors d'une seconde exécution.
- Vérification de la base SQLite depuis le conteneur Docker.

## 8. Limites

Le fichier source des magasins contient une colonne `Ville`, mais aucune colonne `Région`. L'analyse géographique est donc réalisée par ville.

Le fichier des ventes ne contient pas de prix de vente historique. Le chiffre d'affaires est calculé à partir du prix présent dans la table des produits.