# Architecture du projet — Analyse des ventes d'une PME

## 1. Vue d'ensemble

Le projet repose sur un pipeline ETL développé en Python, utilisant SQLite pour le stockage des données et Docker pour l'exécution de l'application.

L'objectif est de transformer des fichiers CSV en données structurées et exploitables pour l'analyse commerciale.

## 2. Architecture du pipeline ETL

```mermaid
flowchart TD
    A["Sources de données CSV<br/>magasins.csv<br/>produits.csv<br/>ventes.csv"]

    B["Docker Compose"]
    C["Conteneur Python"]

    D["EXTRACT<br/>Lecture et vérification des fichiers"]
    E["TRANSFORM<br/>Traitement et contrôle des données"]
    F["LOAD<br/>Importation dans SQLite"]

    G[("Base de données SQLite<br/>ventes.db")]

    H["Requêtes SQL<br/>analysis.sql"]
    I["Résultats analytiques"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
```

## 3. Composants techniques

| Composant | Rôle |
|---|---|
| CSV | Sources des données commerciales |
| Python | Développement du pipeline ETL |
| SQLite | Stockage des données relationnelles |
| SQL | Analyse et calcul des indicateurs |
| Dockerfile | Construction de l'image Docker |
| Docker Compose | Configuration et lancement du conteneur |
| Volume Docker | Persistance de la base SQLite |

## 4. Organisation de la base de données

La base SQLite contient les tables suivantes :

- **magasins** : informations sur les magasins et leurs villes.
- **produits** : références, noms, prix et stocks des produits.
- **ventes** : transactions commerciales, dates, quantités et références.
- **resultats_analyse** : stockage des résultats analytiques.

Les relations entre les tables permettent de relier les ventes aux magasins et aux produits.

## 5. Processus de traitement des données

### Étape 1 — Extraction

- Vérification de la présence des trois fichiers CSV.
- Lecture des données avec Python.

### Étape 2 — Transformation

- Préparation des données avant leur insertion.
- Conversion des valeurs selon les types attendus.
- Contrôle des doublons.

### Étape 3 — Chargement

- Création de la base SQLite.
- Création des tables et des relations.
- Importation des magasins et des produits.
- Chargement des transactions commerciales.

### Étape 4 — Analyse

Les requêtes SQL permettent de calculer :

- Le chiffre d'affaires global.
- Le chiffre d'affaires par produit.
- Le chiffre d'affaires par ville.
- Les quantités vendues.

## 6. Exécution et persistance

Le pipeline est exécuté dans un conteneur Docker configuré avec Docker Compose.

Commande de lancement :

```bash
docker compose up --build
```

Le volume Docker permet de conserver la base SQLite dans le dossier `data/` du projet.

La séparation entre le code Python, les sources CSV et les requêtes SQL facilite la maintenance et l'évolution du projet.

## 7. Résultats et validation

L'exécution du pipeline a permis de traiter :

- 7 magasins.
- 5 produits.
- 30 ventes.
- 122 unités vendues.
- 5 268,78 € de chiffre d'affaires.

Le mécanisme de détection des doublons a également été vérifié lors d'une seconde exécution.

---

**Projet : Analyse des ventes d'une PME**

**Formation : Data Engineer — Wild Code School**