
import csv
import sqlite3
import hashlib
from pathlib import Path


# ==================================================
# 1. PROJECT PATHS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

MAGASINS_FILE = DATA_DIR / "magasins.csv"
PRODUITS_FILE = DATA_DIR / "produits.csv"
VENTES_FILE = DATA_DIR / "ventes.csv"

DB_PATH = DATA_DIR / "ventes.db"


# ==================================================
# 2. CHECK SOURCE FILES
# ==================================================

def check_files():

    files = [MAGASINS_FILE, PRODUITS_FILE, VENTES_FILE]

    for file_path in files:
        if not file_path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

    print("All source CSV files found.")


# ==================================================
# 3. CREATE DATABASE AND TABLES
# ==================================================

def create_database(connection):

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS magasins (
            id_magasin INTEGER PRIMARY KEY,
            ville TEXT NOT NULL,
            nombre_salaries INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produits (
            id_reference_produit TEXT PRIMARY KEY,
            nom TEXT NOT NULL,
            prix REAL NOT NULL,
            stock INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ventes (
            id_vente INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            id_reference_produit TEXT NOT NULL,
            quantite INTEGER NOT NULL,
            id_magasin INTEGER NOT NULL,
            source_hash TEXT NOT NULL UNIQUE,

            FOREIGN KEY (id_reference_produit)
                REFERENCES produits(id_reference_produit),

            FOREIGN KEY (id_magasin)
                REFERENCES magasins(id_magasin)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resultats_analyse (
            id_resultat INTEGER PRIMARY KEY AUTOINCREMENT,
            type_analyse TEXT NOT NULL,
            dimension TEXT,
            valeur REAL NOT NULL,
            date_calcul TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    print("Database and tables created.")


# ==================================================
# 4. IMPORT MAGASINS
# ==================================================

def import_magasins(connection):

    with open(
        MAGASINS_FILE,
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            connection.execute("""
                INSERT INTO magasins (
                    id_magasin,
                    ville,
                    nombre_salaries
                )
                VALUES (?, ?, ?)

                ON CONFLICT(id_magasin) DO UPDATE SET
                    ville = excluded.ville,
                    nombre_salaries = excluded.nombre_salaries
            """, (
                int(row["ID Magasin"]),
                row["Ville"].strip(),
                int(row["Nombre de salariés"])
            ))

    print("Magasins imported.")


# ==================================================
# 5. IMPORT PRODUITS
# ==================================================

def import_produits(connection):

    with open(
        PRODUITS_FILE,
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            connection.execute("""
                INSERT INTO produits (
                    id_reference_produit,
                    nom,
                    prix,
                    stock
                )
                VALUES (?, ?, ?, ?)

                ON CONFLICT(id_reference_produit) DO UPDATE SET
                    nom = excluded.nom,
                    prix = excluded.prix,
                    stock = excluded.stock
            """, (
                row["ID Référence produit"].strip(),
                row["Nom"].strip(),
                float(row["Prix"]),
                int(row["Stock"])
            ))

    print("Produits imported.")


# ==================================================
# 6. IMPORT VENTES
# ==================================================

def import_ventes(connection):

    imported = 0
    duplicates = 0

    with open(
        VENTES_FILE,
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            date = row["Date"].strip()
            product = row["ID Référence produit"].strip()
            quantity = int(row["Quantité"])
            magasin = int(row["ID Magasin"])

            # Generate a unique hash for each source row
            source_record = (
                f"{date}|{product}|{quantity}|{magasin}"
            )

            source_hash = hashlib.sha256(
                source_record.encode("utf-8")
            ).hexdigest()

            cursor = connection.execute("""
                INSERT OR IGNORE INTO ventes (
                    date,
                    id_reference_produit,
                    quantite,
                    id_magasin,
                    source_hash
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                date,
                product,
                quantity,
                magasin,
                source_hash
            ))

            if cursor.rowcount == 1:
                imported += 1
            else:
                duplicates += 1

    print(f"New sales imported: {imported}")
    print(f"Duplicate sales ignored: {duplicates}")


# ==================================================
# 7. MAIN ETL PIPELINE
# ==================================================

def main():

    print("Starting ETL pipeline...")

    check_files()

    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("PRAGMA foreign_keys = ON")

        create_database(connection)

        import_magasins(connection)
        import_produits(connection)
        import_ventes(connection)

    print("\nETL pipeline completed successfully!")
    print(f"Database location: {DB_PATH}")


# ==================================================
# 8. EXECUTION
# ==================================================

if __name__ == "__main__":
    main()
