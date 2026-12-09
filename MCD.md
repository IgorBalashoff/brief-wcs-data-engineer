
# MCD — Modèle Conceptuel de Données

## 1. Table MAGASINS

| Attribut | Description | Type | Contrainte |
|---|---|---|---|
| id_magasin | Identifiant du magasin | INTEGER | PK |
| ville | Ville du magasin | TEXT | NOT NULL |
| region | Région administrative française | TEXT | |
| nombre_salaries | Nombre de salariés | INTEGER | |

## 2. Table PRODUITS

| Attribut | Description | Type | Contrainte |
|---|---|---|---|
| id_reference_produit | Référence du produit | TEXT | PK |
| nom | Nom du produit | TEXT | NOT NULL |
| prix | Prix unitaire | REAL | NOT NULL |
| stock | Quantité en stock | INTEGER | |

## 3. Table VENTES

| Attribut | Description | Type | Contrainte |
|---|---|---|---|
| id_vente | Identifiant de la vente | INTEGER | PK, AUTOINCREMENT |
| date | Date de la vente | TEXT | NOT NULL |
| id_reference_produit | Référence du produit vendu | TEXT | FK |
| quantite | Quantité vendue | INTEGER | NOT NULL |
| id_magasin | Identifiant du magasin | INTEGER | FK |
| source_hash | Empreinte unique de la ligne source | TEXT | UNIQUE, NOT NULL |

## 4. Table RESULTATS_ANALYSE

| Attribut | Description | Type | Contrainte |
|---|---|---|---|
| id_resultat | Identifiant du résultat | INTEGER | PK, AUTOINCREMENT |
| type_analyse | Type d'analyse réalisée | TEXT | NOT NULL |
| dimension | Dimension analysée | TEXT | |
| valeur | Valeur calculée | REAL | NOT NULL |
| date_calcul | Date et heure du calcul | TEXT | DEFAULT CURRENT_TIMESTAMP |

## 5. Relations entre les tables

- MAGASINS (1) —— (N) VENTES
- PRODUITS (1) —— (N) VENTES

Chaque vente est associée à un seul magasin et à un seul produit.

Un magasin peut réaliser plusieurs ventes.
Un produit peut apparaître dans plusieurs ventes.

La table RESULTATS_ANALYSE stocke les résultats des requêtes SQL. Elle ne possède pas de relation directe avec les autres tables.

## 6. Enrichissement des données

Le fichier source MAGASINS contient la ville, mais pas la région administrative.

Le champ `region` a donc été ajouté lors de l'intégration des données dans SQLite, à partir d'une correspondance entre les villes fournies et leurs régions administratives françaises.

Cette correspondance est définie dans le script Python (`REGIONS_BY_CITY`).
