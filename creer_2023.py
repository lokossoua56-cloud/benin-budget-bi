import pandas as pd

def save(nom, cols, rows):
    d = pd.DataFrame(rows, columns=cols)
    d.insert(0, 'exercice', 2023)
    d.to_csv(f'data/processed/{nom}_2023.csv', index=False)
    return d

r = save('recettes', ['categorie','montant_fcfa'], [
 ('Douanes',442228992671),
 ('Impots',929294643761),
 ('Tresor',159714293282),
 ('ANDF',0),
 ('Dons budgetaires',0),
 ('Fonds de concours',75124768195)])

d = save('depenses', ['categorie','montant_fcfa'], [
 ('Personnel',509690439593),
 ('Charges de la dette',195027264686),
 ('Biens et services',143243565913),
 ('Transferts',318638001397),
 ('Capital financement interieur',543242023593),
 ('Capital financement exterieur',6777870256)])

e = save('execution', ['composante','recettes_fcfa','depenses_fcfa','solde_fcfa'], [
 ('Budget general',1606362697909,1716619165438,-110256467529),
 ('Budget annexe (FNRB)',58144789013,87448924893,-29304135880),
 ('Comptes d affectation speciale',19223892241,8029846078,11194046163)])

t = save('tresorerie', ['sens','categorie','montant_fcfa'], [
 ('charge','Amortissement exterieur',250695228892),
 ('charge','Amortissement interieur',426007016817),
 ('charge','Autres charges',22068816672),
 ('ressource','Ressources exterieures',501288370183),
 ('ressource','Ressources interieures',514956093241),
 ('ressource','Autres ressources',254899948998)])

assert r.montant_fcfa.sum() == 1606362697909
assert d.montant_fcfa.sum() == 1716619165438
assert e.solde_fcfa.sum() == -128366557246
assert t[t.sens=='charge'].montant_fcfa.sum() == 698771062381
assert t[t.sens=='ressource'].montant_fcfa.sum() == 1271144412422

for nom in ['recettes','depenses','execution']:
    x = pd.concat([pd.read_csv(f'data/processed/{nom}_{a}.csv') for a in (2021,2023)])
    x.to_csv(f'data/processed/{nom}.csv', index=False)
print('2023 OK, fichiers combines crees')
