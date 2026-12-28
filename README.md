# Benin State Budget / Budget de l’État du Bénin (2021 vs 2023)

**Live dashboard / Tableau de bord** : [English](https://lokossoua56-cloud.github.io/benin-budget-bi/en.html) · [Français](https://lokossoua56-cloud.github.io/benin-budget-bi/)

## English

**Question:** How did budget execution change between 2021 and 2023?

| KPI (billion CFA francs, current) | 2021 | 2023 |
|---|---|---|
| Revenue | 1,354.3 | 1,683.7 |
| Expenditure | 1,734.0 | 1,812.1 |
| Overall deficit | 379.7 | 128.4 |
| Basic balance (WAEMU) | -432.4 | -196.7 |

- Taxes: +40.8%, from 51.0% to 57.9% of general budget revenue.
- Capital expenditure: +36.4%. Goods and services: -45.8%.
- Debt interest and charges: -37.0% (principal repayment is not included).

**Method:** figures taken from the two settlement laws; general budget, annex budget and special accounts add up to the State totals.

**Limits:** two years only, current prices, no causal analysis.

## Français

**Question :** comment l’exécution du budget a-t-elle évolué entre 2021 et 2023 ?

- Recettes : +24,3 % ; dépenses : +4,5 % ; déficit : de 379,7 à 128,4 milliards FCFA.
- Impôts : +40,8 %, de 51,0 % à 57,9 % des recettes du budget général.
- Dépenses en capital : +36,4 % ; biens et services : -45,8 %.
- Charges financières de la dette : -37,0 % (hors amortissement).

**Méthode :** chiffres tirés des deux lois de règlement ; budget général, budget annexe et comptes spéciaux se recoupent avec les totaux de l’État.

**Limites :** deux années seulement, prix courants, aucune analyse causale.

## Reproduce / Reproduire

`python dashboard.py` (génère `dashboard/index.html`)

`python en.py` (version anglaise, à partir de `docs/index.html`)

**Tools / Outils :** Python, SQL, HTML/CSS/JavaScript, Git, Termux.

**Sources :** lois de règlement n° 2023-02 (gestion 2021) et n° 2025-21 (gestion 2023).

**Author / Auteur :** Assivoin Koffi Abel LOKOSSOU

