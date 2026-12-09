
-- ==================================================
-- WCS SALES ANALYSIS
-- Total revenue, sales by product and by region
-- ==================================================


-- 1. CLEAN PREVIOUS ANALYSIS RESULTS

DELETE FROM resultats_analyse
WHERE type_analyse IN (
    'chiffre_affaires_total',
    'ventes_par_produit',
    'ventes_par_region',
    'ventes_par_ville'
);


-- ==================================================
-- 2. TOTAL REVENUE
-- ==================================================

INSERT INTO resultats_analyse (
    type_analyse,
    dimension,
    valeur
)
SELECT
    'chiffre_affaires_total',
    'Toutes les ventes',
    ROUND(SUM(v.quantite * p.prix), 2)
FROM ventes v
JOIN produits p
    ON v.id_reference_produit = p.id_reference_produit;


-- ==================================================
-- 3. SALES BY PRODUCT
-- ==================================================

INSERT INTO resultats_analyse (
    type_analyse,
    dimension,
    valeur
)
SELECT
    'ventes_par_produit',
    p.nom || ' (' || p.id_reference_produit || ')',
    ROUND(SUM(v.quantite * p.prix), 2)
FROM ventes v
JOIN produits p
    ON v.id_reference_produit = p.id_reference_produit
GROUP BY
    p.id_reference_produit,
    p.nom
ORDER BY
    SUM(v.quantite * p.prix) DESC;


-- ==================================================
-- 4. SALES BY REGION
-- ==================================================

INSERT INTO resultats_analyse (
    type_analyse,
    dimension,
    valeur
)
SELECT
    'ventes_par_region',
    COALESCE(m.region, 'Région inconnue'),
    ROUND(SUM(v.quantite * p.prix), 2)
FROM ventes v
JOIN produits p
    ON v.id_reference_produit = p.id_reference_produit
JOIN magasins m
    ON v.id_magasin = m.id_magasin
GROUP BY
    COALESCE(m.region, 'Région inconnue')
ORDER BY
    SUM(v.quantite * p.prix) DESC;


-- ==================================================
-- 5. DISPLAY ANALYSIS RESULTS
-- ==================================================

SELECT
    type_analyse,
    dimension,
    valeur,
    date_calcul
FROM resultats_analyse
ORDER BY
    type_analyse,
    valeur DESC;
