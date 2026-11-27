#!/usr/bin/env python3
"""
Troca os caminhos provisórios das imagens pelos URLs definitivos do Brevo.

Uso:
  1. Faça upload de todos os arquivos da pasta assets/ na biblioteca de imagens do Brevo.
  2. Copie o URL público de cada arquivo para ferramentas/urls.csv (formato: arquivo;url).
  3. Na pasta black-pass/, rode:  python3 ferramentas/substituir-urls.py
  4. Será gerado black-pass-email-final.html, pronto para colar no editor HTML do Brevo.

O script avisa se algum arquivo ficou sem URL e não sobrescreve o HTML original.
"""
import csv, re, sys, pathlib

base = pathlib.Path(__file__).resolve().parent.parent
src = base / 'black-pass-email.html'
csv_path = base / 'ferramentas' / 'urls.csv'
out = base / 'black-pass-email-final.html'

html = src.read_text(encoding='utf-8')
mapa = {}
with open(csv_path, encoding='utf-8') as f:
    for row in csv.reader(f, delimiter=';'):
        if len(row) >= 2 and row[0].strip() and not row[0].startswith('#'):
            arquivo, url = row[0].strip(), row[1].strip()
            if url and not url.startswith('COLE_AQUI'):
                mapa[arquivo] = url

usados = sorted(set(re.findall(r'https://SUBSTITUIR-URL-BREVO/([\w.-]+)', html)))
faltando = [a for a in usados if a not in mapa]
for a in usados:
    if a in mapa:
        if not mapa[a].startswith('https://'):
            sys.exit(f'ERRO: o URL de {a} precisa começar com https://')
        html = html.replace(f'https://SUBSTITUIR-URL-BREVO/{a}', mapa[a])

out.write_text(html, encoding='utf-8')
print(f'Gerado: {out.name}  ({len(html.encode())/1024:.1f} KB)')
if faltando:
    print('ATENÇÃO, arquivos ainda sem URL (o e-mail mostrará imagem quebrada):')
    for a in faltando:
        print('  -', a)
    sys.exit(1)
print('Todas as imagens foram substituídas.')
