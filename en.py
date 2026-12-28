import re
src = open('docs/index.html', encoding='utf-8').read()
src = re.sub(r'<p class="lang">.*?</p>', '', src)

T = {
 'lang="fr"': 'lang="en"',
 'Budget du Bénin 2021 et 2023': 'Benin Budget 2021 and 2023',
 'Bénin : le déficit est passé de 379,7 à 128,4 milliards FCFA': 'Benin: the deficit fell from 379.7 to 128.4 billion CFA francs',
 'Exécution du budget de l’État, 2021 et 2023. Montants en milliards FCFA courants.': 'State budget execution, 2021 and 2023. Amounts in billion CFA francs, current prices.',
 'Budget général seul. Les totaux en haut incluent aussi le budget annexe (FNRB) et les comptes d’affectation spéciale.': 'General budget only. The totals at the top also include the annexed budget (FNRB pension fund) and the special accounts.',
 'Sources : lois de règlement n° 2023-02 et n° 2025-21. Analyse : Assivoin Koffi Abel LOKOSSOU.': 'Sources: budget settlement laws no. 2023-02 and no. 2025-21. Analysis: Assivoin Koffi Abel LOKOSSOU.',
 'Recettes du budget général': 'General budget revenue',
 'Dépenses du budget général': 'General budget expenditure',
 'Trésorerie 2023': 'Cash and financing 2023',
 'Capital financement interieur': 'Capital (domestic financing)',
 'Capital financement exterieur': 'Capital (external financing)',
 'Amortissement interieur': 'Domestic debt repayment',
 'Amortissement exterieur': 'External debt repayment',
 'Ressources interieures': 'Domestic financing',
 'Ressources exterieures': 'External financing',
 'Autres ressources': 'Other resources',
 'Autres charges': 'Other cash outflows',
 'Fonds de concours': 'Project grants and contributions',
 'Dons budgetaires': 'Budget grants',
 'Charges de la dette': 'Debt interest and charges',
 'Biens et services': 'Goods and services',
 '>Impots ': '>Taxes ', '>Douanes ': '>Customs ', '>Tresor ': '>Treasury ',
 '>ANDF ': '>Land agency (ANDF) ', '>Personnel ': '>Staff ', '>Transferts ': '>Transfers ',
 '<td>Variation</td>': '<td>Change</td>',
 "['Recettes','Dépenses','Trésorerie']": "['Revenue','Expenditure','Financing']",
 '<th>Recettes</th>': '<th>Revenue</th>', '<th>Dépenses</th>': '<th>Expenditure</th>', '<th>Déficit</th>': '<th>Deficit</th>',
 "'-100,0 %'": "'-100.0%'", "'aucun montant en 2023'": "'no amount in 2023'",
 '2021 : ${c[1]}': '2021: ${c[1]}',
}
for fr in sorted(T, key=len, reverse=True):
    src = src.replace(fr, T[fr])

def nombres(s):
    s = re.sub(r'(\d) (?=\d{3},)', r'\1;', s)        # milliers
    s = re.sub(r'(\d),(\d)(?!\d)', r'\1.\2', s)      # décimales
    s = re.sub(r'(\d);(?=\d{3}\.)', r'\1,', s)
    return re.sub(r'(\d) %', r'\1%', s)

parts = re.split(r'(<style>.*?</style>|<script>.*?</script>)', src, flags=re.S)
en = ''.join(p if p.startswith(('<style', '<script')) else
             re.sub(r'>([^<]+)<', lambda m: '>' + nombres(m.group(1)) + '<', p) for p in parts)

def lien(page, href, label):
    return page.replace('</h1>', f'</h1><p class="lang"><a href="{href}">{label}</a></p>', 1)

fr = open('docs/index.html', encoding='utf-8').read()
fr = re.sub(r'<p class="lang">.*?</p>', '', fr)
open('docs/index.html', 'w', encoding='utf-8').write(lien(fr, 'en.html', 'English version'))
open('docs/en.html', 'w', encoding='utf-8').write(lien(en, 'index.html', 'Version française'))
print('OK : docs/en.html (EN) et docs/index.html (FR)')
