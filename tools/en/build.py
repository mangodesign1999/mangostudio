#!/usr/bin/env python3
"""Genera la versione inglese del sito (cartella en/) dalle pagine italiane.

Uso, dalla cartella del sito:
    python3 tools/en/build.py

Cosa fa:
  1. Nelle pagine italiane aggiunge, se mancano, i tag hreflang e il selettore IT/EN nell'header.
  2. Copia ogni pagina in en/ (en/index.html, en/progetti/<slug>.html), riscrive i percorsi
     di immagini, video, CSS e JS, imposta lingua, canonical e og:locale e applica le traduzioni
     di tools/en/strings.py.
  3. Si ferma con un errore se una frase italiana da tradurre non si trova più nella pagina,
     e alla fine elenca i testi che sembrano ancora in italiano.

Le pagine in en/ vengono sovrascritte a ogni esecuzione: non modificarle a mano,
modifica la pagina italiana e le traduzioni in strings.py, poi rilancia lo script.
"""
import os
import re
import sys
import unicodedata
import urllib.parse
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from strings import COMMON, PAGES  # noqa: E402

SITE = 'https://mangostudio.it'

# Pagine progetto tradotte. Le bozze nascoste (noindex) restano solo in italiano.
PROJECTS = ['ysl', 'tabasco', 'apex', 'gottardo', 'line-up', 'zephyn', 'cajiga',
            'experiment-1', 'redbox-series', 'noch-caffe', 'misematch', 'mad']
UNTRANSLATED = sorted(
    f[:-5] for f in os.listdir(os.path.join(ROOT, 'progetti'))
    if f.endswith('.html') and f[:-5] not in PROJECTS
)


class BuildError(Exception):
    pass


# ── Markup del selettore lingua e dei tag hreflang ──

def lang_switch(current, other_href):
    if current == 'it':
        return ('<span class="lang-switch" role="group" aria-label="Lingua">'
                '<span aria-current="true">IT</span>'
                f'<a href="{other_href}" hreflang="en" lang="en" aria-label="English version">EN</a>'
                '</span>')
    return ('<span class="lang-switch" role="group" aria-label="Language">'
            f'<a href="{other_href}" hreflang="it" lang="it" aria-label="Versione italiana">IT</a>'
            '<span aria-current="true">EN</span>'
            '</span>')


def hreflang_block(it_url, en_url, indent):
    return (f'{indent}<link rel="alternate" hreflang="it" href="{it_url}">\n'
            f'{indent}<link rel="alternate" hreflang="en" href="{en_url}">\n'
            f'{indent}<link rel="alternate" hreflang="x-default" href="{it_url}">\n')


# ── Utilità ──

def flexible(text):
    """Regex che trova il testo con spazi e a capo flessibili."""
    parts = re.split(r'\s+', text.strip())
    lead = r'\s*' if text[:1].isspace() else ''
    trail = r'\s+' if text[-1:].isspace() else ''
    return lead + r'\s+'.join(re.escape(p) for p in parts) + trail


def translate(html, required, optional, page):
    pairs = [(it, en, True) for it, en in required] + [(it, en, False) for it, en in optional]
    # Prima le frasi più lunghe, così una voce corta non spezza una frase lunga
    pairs.sort(key=lambda p: len(p[0]), reverse=True)
    missing = []
    for it, en, needed in pairs:
        html, n = re.subn(flexible(it), lambda m: en, html)
        if n == 0 and needed:
            missing.append(it)
    if missing:
        lines = '\n'.join('  - ' + (m if len(m) < 110 else m[:107] + '...') for m in missing)
        raise BuildError(f'{page}: testi italiani non trovati (aggiorna tools/en/strings.py):\n{lines}')
    return html


def root_entries():
    skip = {'progetti', 'en', 'tools', 'index.html'}
    dirs, files = [], []
    for n in os.listdir(ROOT):
        if n.startswith('.') or n in skip:
            continue
        # Il nome su disco può essere in NFD (macOS), nell'HTML in NFC: accetta entrambi
        forms = {urllib.parse.quote(unicodedata.normalize(f, n)) for f in ('NFC', 'NFD')}
        (dirs if os.path.isdir(os.path.join(ROOT, n)) else files).extend(forms)
    by_len = lambda xs: sorted(xs, key=len, reverse=True)
    return by_len(dirs), by_len(files)


def rewrite_paths_home(html):
    # Solo percorsi veri: una cartella seguita da "/" o un file seguito dalla fine dell'attributo
    dirs, files = root_entries()
    alt = lambda xs: '|'.join(re.escape(x) for x in xs)
    html = re.sub(r'(?<=["\'(\s,])(' + alt(dirs) + r')(?=/)', r'../\1', html)
    html = re.sub(r'(?<=["\'(\s,])(' + alt(files) + r')(?=["\'#?])', r'../\1', html)
    drafts = '|'.join(re.escape(s) for s in UNTRANSLATED)
    if drafts:
        html = re.sub(r'(?<=["\'])progetti/(' + drafts + r')(?=["\'#])', r'../progetti/\1', html)
    return html


def rewrite_paths_project(html):
    html = re.sub(r'(?<=["\'(\s,])\.\./(?!index\.html)', '../../', html)
    drafts = '|'.join(re.escape(s) for s in UNTRANSLATED)
    if drafts:
        html = re.sub(r'(?<=["\'])(' + drafts + r')(?=["\'#])', r'../../progetti/\1', html)
    return html


# ── Pagine ──

def page_list():
    pages = [dict(key='index', src='index.html', dst='en/index.html',
                  it_url=f'{SITE}/', en_url=f'{SITE}/en/',
                  it_href='en/', en_href='../')]
    for slug in PROJECTS:
        pages.append(dict(key=slug, src=f'progetti/{slug}.html', dst=f'en/progetti/{slug}.html',
                          it_url=f'{SITE}/progetti/{slug}', en_url=f'{SITE}/en/progetti/{slug}',
                          it_href=f'../en/progetti/{slug}', en_href=f'../../progetti/{slug}'))
    return pages


def prepare_italian(p, html):
    """Aggiunge hreflang e selettore lingua alla pagina italiana, se mancano."""
    changed = False
    if 'hreflang="en"' not in html:
        m = re.search(r'^([ \t]*)<link rel="canonical" href="[^"]+">\n', html, re.M)
        if not m:
            raise BuildError(f'{p["src"]}: tag canonical non trovato')
        html = html[:m.end()] + hreflang_block(p['it_url'], p['en_url'], m.group(1)) + html[m.end():]
        changed = True
    # Versione precedente: selettore nell'header, ora spostato nel footer
    html, n = re.subn(r'^[ \t]*<div class="lang-switch"[^\n]*</div>\n', '', html, flags=re.M)
    changed = changed or n > 0
    if 'class="lang-switch"' not in html:
        # Nel footer, subito prima del link Privacy
        m = re.search(r'<footer>.*?(<span>)?(<a href="(?:\.\./)?privacy\.html")', html, re.S)
        if not m:
            raise BuildError(f'{p["src"]}: link Privacy del footer non trovato')
        switch = lang_switch('it', p['it_href'])
        if m.group(1):
            # Footer a colonne: <span><selettore> · <a>Privacy</a> · © 2026</span>
            insert = switch + ' · '
        else:
            # Footer con i link a destra: il selettore è una voce a sé
            indent = re.search(r'([ \t]*)$', html[:m.start(2)]).group(1)
            insert = switch + '\n' + indent
        html = html[:m.start(2)] + insert + html[m.start(2):]
        changed = True
    return html, changed


def build_english(p, html):
    it_switch = lang_switch('it', p['it_href'])
    if it_switch not in html:
        raise BuildError(f'{p["src"]}: il selettore lingua è stato modificato a mano, ripristinalo o cancellalo')
    m = re.search(r'(?:[ \t]*<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n)+', html)
    hreflang = m.group(0)

    # Segnaposto: percorsi e URL di questi blocchi non vanno riscritti
    html = html.replace(it_switch, '@@LANG_SWITCH@@').replace(hreflang, '@@HREFLANG@@')

    html = html.replace('<html lang="it">', '<html lang="en">', 1)
    html = html.replace('<meta property="og:locale" content="it_IT">', '<meta property="og:locale" content="en_US">')
    html = html.replace('"inLanguage": "it-IT"', '"inLanguage": "en"')

    if p['key'] == 'index':
        html = html.replace(f'<link rel="canonical" href="{p["it_url"]}">', f'<link rel="canonical" href="{p["en_url"]}">')
        html = html.replace(f'property="og:url" content="{p["it_url"]}"', f'property="og:url" content="{p["en_url"]}"')
        html = translate(html, PAGES['index'], [], p['src'])
        html = rewrite_paths_home(html)
    else:
        html = html.replace(f'"{p["it_url"]}', f'"{p["en_url"]}')
        html = html.replace(f'"item": "{SITE}/"', f'"item": "{SITE}/en/"')
        html = translate(html, PAGES[p['key']], COMMON, p['src'])
        html = rewrite_paths_project(html)

    html = html.replace('@@LANG_SWITCH@@', lang_switch('en', p['en_href']))
    html = html.replace('@@HREFLANG@@', hreflang)
    return html


# ── Controllo dei testi rimasti in italiano ──

ITALIAN = re.compile(r"\b(il|lo|la|gli|della|delle|dei|degli|per|che|una|uno|con|sono|nel|nella|"
                     r"progetto|progetti|scopri|contatti|chi|tutti|stampa|anche|questo|questa|"
                     r"sede|presso|laurea|voto|scarica|cambia|galleria|vedi)\b|\s[èé]\s|\b\w+zione\b", re.I)


class TextScan(HTMLParser):
    ATTRS = {'alt', 'aria-label', 'title', 'content', 'data-text'}

    def __init__(self):
        super().__init__()
        self.skip = 0
        self.tag = None
        self.found = []

    def handle_starttag(self, tag, attrs):
        self.tag = tag
        if tag in ('style', 'svg', 'script'):
            self.skip += 1
        for k, v in attrs:
            if k in self.ATTRS and v and not v.startswith('http') and ITALIAN.search(v):
                self.found.append(f'{k}="{v}"')

    def handle_endtag(self, tag):
        if tag in ('style', 'svg', 'script'):
            self.skip -= 1

    def handle_data(self, data):
        text = ' '.join(data.split())
        if not self.skip and text and ITALIAN.search(text):
            self.found.append(text)


def italian_leftovers(html):
    scan = TextScan()
    scan.feed(html)
    found = scan.found
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        found += [s for s in re.findall(r'"([^"]{4,})"', block) if not s.startswith('http') and ITALIAN.search(s)]
    return found


def main():
    warnings = []
    for p in page_list():
        src_path = os.path.join(ROOT, p['src'])
        with open(src_path, encoding='utf-8') as f:
            html = f.read()
        html, changed = prepare_italian(p, html)
        if changed:
            with open(src_path, 'w', encoding='utf-8') as f:
                f.write(html)
            print(f'  aggiornata {p["src"]} (hreflang / selettore lingua)')

        en = build_english(p, html)
        dst_path = os.path.join(ROOT, p['dst'])
        os.makedirs(os.path.dirname(dst_path), exist_ok=True)
        with open(dst_path, 'w', encoding='utf-8') as f:
            f.write(en)
        print(f'  creata    {p["dst"]}')

        for text in italian_leftovers(en):
            warnings.append(f'{p["dst"]}: {text[:120]}')

    if warnings:
        print('\nTesti che sembrano ancora in italiano (controlla se vanno tradotti):')
        for w in warnings:
            print('  ' + w)


if __name__ == '__main__':
    try:
        main()
    except BuildError as e:
        print('Errore: ' + str(e), file=sys.stderr)
        sys.exit(1)
