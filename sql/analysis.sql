
-- ==================================================
-- WCS PROJECT: SALES ANALYSIS
-- ==================================================

-- 1. Remove previous analysis results

DELETE FROM resultats_analyse
WHERE type_analyse IN (
    'chiffre_affaires_total',
    'ventes_par_produit',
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
    'Tous magasins',
    COALESCE(ROUND(SUM(v.quantite * p.prix), 2), 0)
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
    p.nom,
    ROUND(SUM(v.quantite * p.prix), 2)
FROM ventes v
JOIN produits p
    ON v.id_reference_produit = p.id_reference_produit
GROUP BY p.nom;


-- ==================================================
-- 4. SALES BY CITY
-- ==================================================

INSERT INTO resultats_analyse (
    type_analyse,
    dimension,
    valeur
)
SELECT
    'ventes_par_ville',
    m.ville,
    ROUND(SUM(v.quantite * p.prix), 2)
FROM ventes v
JOIN produits p
    ON v.id_reference_produit = p.id_reference_produit
JOIN magasins m
    ON v.id_magasin = m.id_magasin
GROUP BY m.ville;


-- ==================================================
-- 5. DISPLAY ANALYSIS RESULTS
-- ==================================================

SELECT
    type_analyse,
    dimension,
    valeur
FROM resultats_analyse
ORDER BY type_analyse, valeur DESC;
