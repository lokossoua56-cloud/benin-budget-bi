import pandas as pd

def save(nom, cols, rows):
    d = pd.DataFrame(rows, columns=cols)
    d.insert(0, 'exercice', 2021)
    d.to_csv(f'data/processed/{nom}_2021.csv', index=False)
    return d

r = save('recettes', ['categorie','montant_fcfa'], [
 ('Douanes',362432047471),
 ('Impots',659998744501),
 ('Tresor',175116270707),
 ('ANDF',3388290056),
 ('Dons budgetaires',37378299416),
 ('Fonds de concours',54617855681)])

d = save('depenses', ['categorie','montant_fcfa'], [
 ('Personnel',396632819951),
 ('Charges de la dette',309352980865),
 ('Biens et services',264167632815),
 ('Transferts',262465612168),
 ('Capital financement interieur',401519421555),
 ('Capital financement exterieur',1846772996)])

e = save('execution', ['composante','recettes_fcfa','depenses_fcfa','solde_fcfa'], [
 ('Budget general',1292931507832,1635985240350,-343053732518),
 ('Budget annexe (FNRB)',49345366070,89299418139,-39954052069),
 ('Comptes d affectation speciale',12040069807,8707588025,3332481782)])

assert r.montant_fcfa.sum() == 1292931507832
assert d.montant_fcfa.sum() == 1635985240350
assert e.solde_fcfa.sum() == -379675302805
print('2021 OK')
