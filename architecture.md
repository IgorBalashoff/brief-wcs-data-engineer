
# Architecture du projet — Analyse des ventes PME

## 1. Vue d'ensemble

Le projet repose sur un pipeline ETL exécuté dans un conteneur Docker.

## 2. Schéma d'architecture

```mermaid
flowchart TD
    A["Fichiers CSV<br/>magasins.csv<br/>produits.csv<br/>ventes.csv"]
    B["Docker Compose"]
    C["Conteneur Python"]
    D["Extraction des données"]
    E["Transformation et validation"]
    F["Chargement ETL"]
    G[("Base SQLite<br/>ventes.db")]
    H["Requêtes SQL"]
    I["Résultats d'analyse<br/>Chiffre d'affaires<br/>Produits et villes"]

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

- CSV : fichiers sources des magasins, produits et ventes.
- Docker Compose : configuration et lancement du conteneur.
- Python : extraction, transformation et chargement des données.
- SQLite : stockage des données relationnelles.
- SQL : calcul des indicateurs commerciaux.
- Volume Docker : conservation de la base SQLite dans le dossier `data/`.

## 4. Flux de données

1. Les fichiers CSV sont placés dans le dossier `data/`.
2. Docker Compose lance le conteneur Python.
3. Python lit et vérifie les fichiers sources.
4. Les données sont chargées dans SQLite.
5. Les doublons de ventes sont ignorés.
6. Les requêtes SQL calculent les indicateurs commerciaux.
7. Les résultats sont enregistrés dans la base de données.

## 5. Persistance des données

La base SQLite est conservée dans `data/ventes.db`.

Le montage du dossier `data/` permet de conserver les données après l'arrêt du conteneur.
