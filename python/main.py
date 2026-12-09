
import csv
import sqlite3
import hashlib
import io
import requests
from pathlib import Path


# ==================================================
# 1. PROJECT PATHS AND SOURCE URLS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "ventes.db"

URLS = {
    "magasins": (
        "https://docs.google.com/spreadsheets/d/e/"
        "2PACX-1vSawI56WBC64foMT9pKCiY594fBZk9Lyj8_bxfgmq-"
        "8ck_jw1Z49qDeMatCWqBxehEVoM6U1zdYx73V/pub"
        "?gid=714623615&single=true&output=csv"
    ),
    "produits": (
        "https://docs.google.com/spreadsheets/d/e/"
        "2PACX-1vSawI56WBC64foMT9pKCiY594fBZk9Lyj8_bxfgmq-"
        "8ck_jw1Z49qDeMatCWqBxehEVoM6U1zdYx73V/pub"
        "?gid=0&single=true&output=csv"
    ),
    "ventes": (
        "https://docs.google.com/spreadsheets/d/e/"
        "2PACX-1vSawI56WBC64foMT9pKCiY594fBZk9Lyj8_bxfgmq-"
        "8ck_jw1Z49qDeMatCWqBxehEVoM6U1zdYx73V/pub"
        "?gid=760830694&single=true&output=csv"
    )
}


# ==================================================
# 2. COLLECT CSV DATA THROUGH HTTP
# ==================================================

def fetch_csv(url, source_name):

    print(f"Downloading {source_name} from source URL...")

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    response.encoding = "utf-8-sig"

    reader = csv.DictReader(io.StringIO(response.text))

    print(f"{source_name} successfully downloaded.")

    return reader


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

    reader = fetch_csv(URLS["magasins"], "Magasins")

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

    reader = fetch_csv(URLS["produits"], "Produits")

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

    reader = fetch_csv(URLS["ventes"], "Ventes")

    for row in reader:

        date = row["Date"].strip()
        product = row["ID Référence produit"].strip()
        quantity = int(row["Quantité"])
        magasin = int(row["ID Magasin"])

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

    DATA_DIR.mkdir(parents=True, exist_ok=True)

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
