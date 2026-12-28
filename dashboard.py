import csv, io, subprocess

def q(sql):
    out = subprocess.check_output(['psql','-d','benin_budget','--csv','-c',sql], text=True)
    return list(csv.DictReader(io.StringIO(out)))

def md(v):
    return f'{v/1e9:,.1f}'.replace(',', ' ').replace('.', ',')

def var(a, b):
    return f'{(b/a-1)*100:+.1f} %'.replace('.', ',') if a else 'n.d.'

def barres(table):
    rows = q(f'''SELECT categorie,
      SUM(montant_fcfa) FILTER (WHERE exercice=2021) a,
      SUM(montant_fcfa) FILTER (WHERE exercice=2023) b
      FROM {table} GROUP BY 1 ORDER BY b DESC''')
    top = max(int(r[k]) for r in rows for k in 'ab')
    html = ''
    for r in rows:
        a, b = int(r['a']), int(r['b'])
        html += f'<h3>{r["categorie"]} <small>{var(a,b)}</small></h3>'
        for an, v, c in ((2021,a,'a'), (2023,b,'b')):
            html += (f'<div class="l"><span>{an}</span><div class="p">'
                     f'<i class="{c}" style="width:{v/top*100:.1f}%"></i></div>'
                     f'<b>{md(v)}</b></div>')
    return html

t = {int(r['exercice']): r for r in q('''SELECT exercice,
  SUM(recettes_fcfa) r, SUM(depenses_fcfa) d, SUM(solde_fcfa) s
  FROM execution GROUP BY 1''')}
a = {k: int(t[2021][k]) for k in 'rds'}
b = {k: int(t[2023][k]) for k in 'rds'}

totaux = ''.join(
  f'<tr><th>{n}</th><td>{md(abs(a[k]))}</td><td>{md(abs(b[k]))}</td>'
  f'<td>{var(abs(a[k]),abs(b[k]))}</td></tr>'
  for k, n in (('r','Recettes'), ('d','Dépenses'), ('s','Déficit')))

treso = ''.join(
  f'<tr><th>{r["categorie"]}</th><td>{md(int(r["montant_fcfa"]))}</td></tr>'
  for r in q('SELECT categorie, montant_fcfa FROM tresorerie ORDER BY sens, 2 DESC'))

css = '''body{font-family:Georgia,serif;max-width:720px;margin:auto;padding:16px;background:#fff;color:#17231d}
h1{font-size:1.7rem;border-top:8px solid #0b6b46;padding-top:12px}
h2{margin-top:36px;border-bottom:2px solid #e0a800}
h3{font-size:1rem;margin:16px 0 4px} small{color:#b8322a}
table{width:100%;border-collapse:collapse}
th,td{padding:8px 4px;border-bottom:1px solid #ddd;text-align:right} th{text-align:left}
.l{display:flex;align-items:center;gap:8px;font-size:.85rem;margin:3px 0}
.p{flex:1} .p i{display:block;height:14px} .a{background:#b7c4bd} .b{background:#0b6b46}
.l b{width:64px;text-align:right}'''

page = f'''<!doctype html><html lang="fr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Budget du Bénin 2021 et 2023</title><style>{css}</style>
<h1>Bénin : le déficit est passé de {md(-a["s"])} à {md(-b["s"])} milliards FCFA</h1>
<p>Exécution du budget de l’État, 2021 et 2023. Montants en milliards FCFA courants.</p>
<table><tr><th></th><td>2021</td><td>2023</td><td>Variation</td></tr>{totaux}</table>
<h2>Recettes du budget général</h2>{barres("recettes")}
<h2>Dépenses du budget général</h2>{barres("depenses")}
<h2>Trésorerie 2023</h2><table>{treso}</table>
<p><small>Sources : lois de règlement n° 2023-02 et n° 2025-21. Analyse : Assivoin Koffi Abel LOKOSSOU.</small></p>'''

open('dashboard/index.html','w',encoding='utf-8').write(page)
print('Dashboard cree')

with open('dashboard/index.html','a',encoding='utf-8') as f:
    f.write(open('habillage.html',encoding='utf-8').read())
