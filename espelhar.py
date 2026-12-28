"""Espelha a cópia de trabalho (01 - setup/clientes/ortomeg) pro repo de deploy.
Troca os links locais pelos endereços do site e põe as URLs absolutas de ortomeg.com.br.
Uso: python3 espelhar.py  (depois: npx wrangler@4 deploy)"""
import os,shutil
W=os.path.expanduser('~/ClaudeCode/01 - setup/clientes/ortomeg'); R=os.path.dirname(os.path.abspath(__file__)); B='https://ortomeg.com.br'
mapa={'landing-page.html':('index.html','/'),'clinica.html':('clinica.html','/clinica'),'politica-de-privacidade.html':('politica-de-privacidade.html','/politica-de-privacidade')}
for src,(dst,path) in mapa.items():
    s=open(f'{W}/{src}',encoding='utf-8').read()
    s=s.replace('href="landing-page.html"','href="/"').replace('href="clinica.html"','href="/clinica"').replace('href="politica-de-privacidade.html"','href="/politica-de-privacidade"')
    s=s.replace('content="assets/og.jpg"',f'content="{B}/assets/og.jpg"').replace('"image":"assets/fachada.jpg"',f'"image":"{B}/assets/fachada.jpg","url":"{B}/"')
    if 'og:type' in s: s=s.replace('<meta property="og:type" content="website">',f'<meta property="og:type" content="website">\n<meta property="og:url" content="{B}{path}">',1)
    s=s.replace('<link rel="icon"',f'<link rel="canonical" href="{B}{path}">\n<link rel="icon"',1)
    assert 'landing-page.html' not in s and 'href="clinica.html"' not in s, src
    open(f'{R}/{dst}','w',encoding='utf-8').write(s)
shutil.rmtree(f'{R}/assets',ignore_errors=True)
shutil.copytree(f'{W}/assets',f'{R}/assets',ignore=shutil.ignore_patterns('.DS_Store'))
shutil.copy(f'{R}/assets/favicon.ico',f'{R}/favicon.ico')  # navegadores pedem /favicon.ico na raiz
print('espelhado')
