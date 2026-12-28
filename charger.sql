DROP TABLE IF EXISTS recettes, depenses, execution, tresorerie;
CREATE TABLE recettes (exercice int, categorie text, montant_fcfa bigint);
CREATE TABLE depenses (exercice int, categorie text, montant_fcfa bigint);
CREATE TABLE execution (exercice int, composante text, recettes_fcfa bigint, depenses_fcfa bigint, solde_fcfa bigint);
CREATE TABLE tresorerie (exercice int, sens text, categorie text, montant_fcfa bigint);
\copy recettes FROM 'data/processed/recettes.csv' CSV HEADER
\copy depenses FROM 'data/processed/depenses.csv' CSV HEADER
\copy execution FROM 'data/processed/execution.csv' CSV HEADER
\copy tresorerie FROM 'data/processed/tresorerie_2023.csv' CSV HEADER

SELECT categorie,
  SUM(montant_fcfa) FILTER (WHERE exercice=2021) AS a2021,
  SUM(montant_fcfa) FILTER (WHERE exercice=2023) AS a2023,
  ROUND(100.0*(SUM(montant_fcfa) FILTER (WHERE exercice=2023)
    / SUM(montant_fcfa) FILTER (WHERE exercice=2021) - 1), 1) AS variation_pct
FROM depenses GROUP BY categorie ORDER BY a2023 DESC;
