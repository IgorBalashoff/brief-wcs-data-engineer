# Analyse des ventes d'une PME

## 1. Présentation du projet

Ce projet consiste à concevoir et développer un pipeline ETL (Extract, Transform, Load) permettant de collecter, structurer, stocker et analyser les données commerciales d'une PME.

L'objectif est de centraliser les données provenant de trois sources CSV publiées sur Google Sheets dans une base de données relationnelle afin de produire des indicateurs de performance commerciale.

### Sources de données

Les données sont récupérées directement depuis les sources distantes via HTTP :

- `magasins.csv` : informations sur les magasins, leurs villes et le nombre de salariés.
- `produits.csv` : références, prix et stocks des produits.
- `ventes.csv` : historique des transactions commerciales.

## 2. Architecture technique

| Technologie | Utilisation |
|---|---|
| Python 3.12 | Développement et exécution du pipeline ETL |
| Requests | Téléchargement des fichiers CSV via HTTP |
| SQLite | Stockage des données relationnelles |
| SQLite CLI | Consultation et vérification de la base |
| SQL | Requêtes et calcul des indicateurs commerciaux |
| Docker | Conteneurisation des services |
| Docker Compose | Orchestration des deux conteneurs |

### Services Docker

Le projet repose sur deux services :

- app : télécharge les sources CSV, transforme les données et les charge dans SQLite.
- database : fournit un environnement SQLite CLI pour consulter et vérifier la base de données.

Les deux conteneurs accèdent au même fichier SQLite grâce à un volume partagé.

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
│   └── analysis.sql
├── Dockerfile
├── Dockerfile.database
├── docker-compose.yml
├── architecture.md
├── NOTE_ANALYSE.md
├── .gitignore
└── README.md
```
## 4. Pipeline ETL

Le pipeline ETL est développé en Python et comprend les étapes suivantes :

1. Extraction (Extract) : téléchargement des trois fichiers CSV depuis Google Sheets via HTTP avec la bibliothèque Requests.
2. Initialisation : création de la base de données SQLite et des tables nécessaires.
3. Transformation (Transform) : conversion des valeurs selon les types attendus et préparation des données.
4. Contrôle qualité : génération d'une empreinte SHA-256 pour identifier les transactions en double.
5. Chargement (Load) : importation des magasins, des produits et des ventes dans la base SQLite.

Le mécanisme `INSERT OR IGNORE` associé à une contrainte d'unicité permet d'éviter la réimportation des transactions déjà présentes.

Le pipeline garantit ainsi une exécution reproductible.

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

### Construire les images et lancer les services

```bash
docker compose up --build
```

### Vérifier les conteneurs

```bash
docker compose ps
```

Le service `app` exécute le pipeline puis s'arrête normalement une fois le traitement terminé. Le service `database` reste actif pour permettre la consultation de la base.

### Consulter la base SQLite

```bash
docker compose exec database sqlite3 /data/ventes.db
```

Commandes utiles dans SQLite :

```sql
.tables
SELECT COUNT(*) FROM magasins;
SELECT COUNT(*) FROM produits;
SELECT COUNT(*) FROM ventes;
.quit
```

### Arrêter les conteneurs

```bash
docker compose down
```

La base SQLite est conservée dans le dossier `data/` grâce au volume partagé configuré dans `docker-compose.yml`.

Note technique : SQLite est une base de données embarquée qui fonctionne à partir d'un fichier. Le service `database` fournit un environnement de consultation SQLite CLI ; il ne constitue pas un serveur SQL autonome accessible par réseau.

## 7. Tests et contrôle qualité

Le pipeline a été exécuté et testé avec succès.

Résultats des tests :

- Téléchargement HTTP réussi des trois sources CSV.
- 7 magasins importés.
- 5 produits importés.
- 30 ventes présentes dans la base.
- 30 doublons ignorés lors d'une nouvelle exécution.
- Vérification des quatre tables SQLite.
- Accès à la base depuis le conteneur `database`.
- Exécution réussie du pipeline dans le conteneur `app`.

Ces tests confirment le bon fonctionnement du processus d'importation, la persistance des données et la prévention des doublons.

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

Projet réalisé dans le cadre du parcours de formation Data Engineer – Wild Code School.