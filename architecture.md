# Architecture du projet — Analyse des ventes d'une PME

## 1. Vue d'ensemble

Le projet repose sur un pipeline ETL développé en Python, utilisant SQLite pour le stockage des données et Docker Compose pour orchestrer deux conteneurs.

Les données commerciales sont récupérées directement depuis trois sources CSV publiées sur Google Sheets, via des requêtes HTTP.

L'objectif est de collecter, transformer, contrôler et structurer les données afin de permettre leur exploitation dans le cadre d'une analyse commerciale.

## 2. Architecture du pipeline ETL

```mermaid
flowchart TD
    A["Sources de données CSV<br/>Google Sheets<br/>Magasins / Produits / Ventes"]

    B["Docker Compose"]

    C["Conteneur app<br/>Python 3.12"]
    D["Conteneur database<br/>Alpine + SQLite CLI"]

    E["EXTRACT<br/>Téléchargement HTTP<br/>des fichiers CSV"]
    F["TRANSFORM<br/>Conversion des données<br/>et détection des doublons"]
    G["LOAD<br/>Insertion dans SQLite"]

    H[("Base SQLite<br/>data/ventes.db")]

    I["Requêtes SQL<br/>analysis.sql"]
    J["Résultats analytiques<br/>resultats_analyse"]

    A -->|HTTP| E
    B --> C
    B --> D
    C --> E
    E --> F
    F --> G
    G -->|Écriture du fichier partagé| H
    D -->|Accès au volume partagé<br/>et vérification SQL| H
    H --> I
    I --> J
```

## 3. Composants techniques

| Composant | Rôle |
|---|---|
| Google Sheets / CSV | Sources des données commerciales |
| HTTP / Requests | Téléchargement des fichiers CSV |
| Python 3.12 | Développement et exécution du pipeline ETL |
| SQLite | Stockage des données relationnelles |
| SQLite CLI | Consultation et vérification de la base depuis le conteneur database |
| SQL | Analyse et calcul des indicateurs |
| Dockerfile | Construction de l'image du conteneur Python |
| Dockerfile.database | Construction de l'image du conteneur SQLite |
| Docker Compose | Orchestration des deux conteneurs |
| Volume partagé | Accès et persistance du fichier SQLite |

## 4. Organisation de la base de données

La base SQLite contient les tables suivantes :

- magasins : informations sur les magasins, leurs villes et le nombre de salariés.
- produits : références, noms, prix et stocks des produits.
- ventes : transactions commerciales, dates, quantités et références.
- resultats_analyse : stockage des résultats analytiques.

Les relations entre les tables permettent de relier les ventes aux magasins et aux produits grâce aux clés étrangères.

## 5. Processus de traitement des données

### Étape 1 — Extraction

- Connexion aux trois sources CSV publiées sur Google Sheets.
- Téléchargement des données via HTTP avec la bibliothèque Python Requests.
- Vérification des réponses HTTP et lecture des données CSV.

### Étape 2 — Transformation

- Conversion des valeurs selon les types attendus.
- Préparation des données avant leur insertion.
- Calcul d'une empreinte SHA-256 pour identifier les transactions.
- Détection et exclusion des ventes en double.

### Étape 3 — Chargement

- Création de la base SQLite.
- Création des tables et des relations.
- Importation des magasins et des produits.
- Chargement des transactions commerciales.
- Conservation des données dans le fichier SQLite partagé entre les deux conteneurs.

### Étape 4 — Analyse

Les requêtes SQL permettent de calculer :

- Le chiffre d'affaires global.
- Le chiffre d'affaires par produit.
- Le chiffre d'affaires par ville.
- Les quantités vendues.

Les résultats peuvent être enregistrés dans la table `resultats_analyse`.

## 6. Exécution et persistance

Le projet est organisé autour de deux services Docker :

- app : exécute le pipeline ETL Python et récupère les données depuis les sources HTTP.
- database : fournit un environnement SQLite CLI permettant de consulter et de vérifier la base de données.

Les deux conteneurs accèdent au même dossier `data/` grâce à un volume partagé.

Commande de lancement :

```bash
docker compose up --build
```

Vérification de la base depuis le conteneur database :

```bash
docker compose exec database sqlite3 /data/ventes.db
```

La base SQLite étant un système de stockage embarqué fondé sur un fichier, le conteneur database fournit un environnement de consultation et non un serveur SQL autonome accessible par réseau.

## 7. Résultats et validation

L'exécution du pipeline a permis de traiter :

- 7 magasins.
- 5 produits.
- 30 ventes.
- 122 unités vendues.
- 5 268,78 € de chiffre d'affaires.

Le mécanisme de détection des doublons a également été vérifié lors d'une seconde exécution : les 30 transactions déjà présentes ont été reconnues comme doublons et n'ont pas été réinsérées.

La présence des quatre tables et le nombre d'enregistrements ont été vérifiés depuis le conteneur database avec SQLite CLI.

## 8. Limitation des données sources

Les données fournies contiennent une information sur la ville des magasins, mais aucune colonne dédiée à la région.

Par conséquent, l'analyse géographique est réalisée par ville et non par région.

---

Projet : Analyse des ventes d'une PME

Formation : Data Engineer — Wild Code School