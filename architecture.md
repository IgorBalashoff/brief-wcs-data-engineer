# Architecture – WCS Data Engineer Project

## 1. Objectif de l'architecture

L'objectif est de mettre en place une architecture conteneurisée permettant de récupérer des données de ventes depuis Google Sheets, de les transformer, de les stocker dans une base de données SQLite et d'exécuter automatiquement des analyses SQL.

L'architecture repose sur deux services Docker :

- app : exécution du pipeline ETL en Python et des analyses SQL.
- database : environnement SQLite permettant de stocker et de consulter les données.

## 2. Vue d'ensemble de l'architecture

```mermaid
flowchart TD
    A["Google Sheets<br/>CSV : magasins, produits, ventes"]
    B["Service Docker : app<br/>Python 3.12"]
    C["Extraction<br/>Requêtes HTTP"]
    D["Transformation<br/>Nettoyage et SHA-256"]
    E["Chargement<br/>SQLite"]
    F["Service Docker : database<br/>Alpine Linux + SQLite3"]
    G[("Base de données<br/>ventes.db")]
    H["Requêtes SQL<br/>analysis.sql"]
    I[("Table resultats_analyse")]

    A -->|"HTTP / HTTPS"| C
    B --> C
    C --> D
    D --> E
    E -->|"Fichier partagé"| G
    F -->|"Accès au volume partagé"| G
    G --> H
    H --> I
```

## 3. Description des services Docker

### Service 1 : app

Nom du service : `app`

Image de base : `python:3.12-slim`

Rôle :
- Télécharger les fichiers CSV depuis Google Sheets.
- Extraire les données des magasins, des produits et des ventes.
- Transformer les données et enrichir les magasins avec une région.
- Calculer une empreinte SHA-256 pour identifier les ventes déjà importées.
- Insérer les données dans la base SQLite.
- Exécuter automatiquement les requêtes SQL d'analyse.
- Enregistrer les résultats dans `resultats_analyse`.

Volume partagé :

`./data:/app/data`

Ce volume permet à l'application d'accéder au fichier SQLite persistant.

### Service 2 : database

Nom du service : `database`

Image de base : `alpine:3.20`

Logiciel installé : SQLite3

Rôle :
- Fournir l'environnement de stockage SQLite.
- Conserver le fichier `ventes.db`.
- Permettre la consultation de la base avec la commande `sqlite3`.

Volume partagé :

`./data:/data`

Le fichier de base de données est accessible depuis le conteneur à l'emplacement `/data/ventes.db`.

## 4. Flux de données

Le fonctionnement du pipeline suit les étapes suivantes :

1. Extraction : téléchargement des trois fichiers CSV depuis Google Sheets à l'aide de requêtes HTTP.
2. Transformation : lecture des données, normalisation et enrichissement des magasins avec les régions françaises.
3. Déduplication : calcul d'une empreinte SHA-256 pour chaque vente afin d'éviter les doublons.
4. Chargement : insertion et mise à jour des données dans les tables SQLite.
5. Analyse : exécution automatique du fichier `sql/analysis.sql`.
6. Stockage des résultats : enregistrement du chiffre d'affaires total, du chiffre d'affaires par produit et du chiffre d'affaires par région dans `resultats_analyse`.

## 5. Communication entre les composants

| Source | Destination | Type de communication |
|---|---|---|
| Service `app` | Google Sheets | HTTP / HTTPS |
| Service `app` | Fichier SQLite | Accès au volume partagé |
| Service `database` | Fichier SQLite | Accès au volume partagé |
| Service `app` | Fichier `analysis.sql` | Lecture locale |

Les deux conteneurs partagent le répertoire `data` de la machine hôte.

Ports :
- Port HTTP/HTTPS sortant : 80/443 selon l'URL distante.
- Aucun port SQL n'est exposé.
- SQLite est une base de données embarquée fonctionnant directement sur un fichier, et non un serveur SQL accessible par le réseau.

## 6. Persistance des données

Le fichier `ventes.db` est conservé dans le répertoire local `data/`.

Le montage des volumes Docker permet de préserver les données même lorsque les conteneurs sont arrêtés ou recréés.

La déduplication des ventes garantit qu'une nouvelle exécution du pipeline ne crée pas de doublons.

## 7. Dépendances et ordre d'exécution

Le service `app` dépend du service `database`.

La configuration Docker Compose utilise `depends_on` avec la condition `service_started` afin de démarrer le service de stockage avant l'application.

Le pipeline est ensuite exécuté automatiquement par le conteneur `app`.

## 8. Choix techniques

| Technologie | Utilisation |
|---|---|
| Docker | Conteneurisation |
| Docker Compose | Orchestration des services |
| Python 3.12 | Développement du pipeline ETL |
| Requests | Téléchargement des fichiers CSV |
| SQLite3 | Stockage des données |
| SQL | Analyses et agrégations |
| SHA-256 | Identification des ventes en double |
| Google Sheets | Source des données CSV |

## 9. Limites de l'architecture

SQLite est une base de données embarquée : elle ne fonctionne pas comme un serveur SQL indépendant et ne nécessite donc pas de port réseau dédié.

Les régions françaises sont ajoutées à partir d'une correspondance entre les villes et les régions dans le script Python, car le fichier CSV des magasins ne contient pas de colonne `Région`.

Le chiffre d'affaires est calculé à partir du prix présent dans la table `produits`. Les fichiers sources ne fournissent pas d'historique des prix au moment de chaque vente.