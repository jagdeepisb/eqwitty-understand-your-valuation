"""Emit the offline reading edition on stdout using Python-Markdown 3.7 and the two pinned TTFs."""
import argparse
from base64 import b64encode
from hashlib import sha256
from html import escape
from pathlib import Path
import posixpath
import re
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

import markdown

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    'methodology.md': 'method',
    'handbook/operating.md': 'operating',
    'handbook/rights.md': 'rights',
    'handbook/offer-and-funding.md': 'offers',
    'examples/offer-review.md': 'offer-cases',
    'examples/operating.md': 'forecast',
    'examples/decisions.md': 'decisions',
    'examples/worked-example.md': 'simple',
    'templates/decision-record.md': 'workpaper',
    'research/sources.md': 'sources',
}


def source(path):
    return (ROOT / path).read_text(encoding='utf-8')


def font_face(path, digest, name, weight):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f'Unexpected font bytes for {name}')
    font = b64encode(data).decode('ascii')
    return f"@font-face{{font-family:'{name}';font-style:normal;font-weight:{weight};src:url(data:font/ttf;base64,{font}) format('truetype');}}"


def panel(path):
    identity = PAGES[path]
    text = source(path)
    if path == 'methodology.md':
        text = text.replace('# Understand your valuation', '# Methodology', 1)
        text = text.split('## Decision protocol\n', 1)[0] + '\n[Read or copy the full decision protocol](prompts/master.md).\n'
    fragment = markdown.markdown(text, extensions=['tables','fenced_code','toc'], output_format='xhtml')
    doc = ET.fromstring('<section>' + fragment + '</section>')
    doc.set('id', identity)
    doc.set('data-source-sha256', sha256((ROOT / path).read_bytes()).hexdigest())
    for element in doc.iter():
        if re.fullmatch(r'h[1-5]', element.tag):
            element.tag = 'h' + str(int(element.tag[1:]) + 1)
            element.set('id', identity + '-' + element.attrib['id'])
        if element.tag == 'a':
            url = urlsplit(element.attrib['href'])
            if url.scheme in ('http','https'):
                continue
            dest = posixpath.normpath(posixpath.join(posixpath.dirname(path), url.path)) if url.path else path
            anchors = {**PAGES, 'prompts/master.md':'prompt','resources/reading-edition.html':'top',
                       'examples/operating-input.json':'input'}
            if dest not in anchors:
                raise ValueError(f'Unmapped internal reference: {dest}')
            element.set('href', '#' + anchors[dest] + ('-' + url.fragment if url.fragment else ''))
    for parent in list(doc.iter()):
        for index, child in enumerate(list(parent)):
            if child.tag == 'table':
                frame = ET.Element('div', {'class':'table-scroll','tabindex':'0','role':'region',
                                           'aria-label':'Scrollable table in ' + identity})
                parent.remove(child)
                parent.insert(index,frame)
                frame.append(child)
    return ET.tostring(doc,encoding='unicode',method='html')


def copy_field(key, label, value):
    return (f'<div class="actions"><button type="button" data-copy="{key}">Copy {label}</button>'
            f'<span role="status" id="{key}-status"></span></div>'
            f'<textarea id="{key}" aria-label="{label}" readonly spellcheck="false">{escape(value)}</textarea>')


def build(display_font, text_font):
    css = font_face(display_font,'7209bbb75fc0f5c546a5f5773b0db74ffc6abf04c2148c1105cace5765a96bdb','Space Grotesk','700')
    css += font_face(text_font,'a95a338942aa357145427be7c963ff691f9fe859c3512d9c0483e1914d57a208','DM Sans','400')
    css += source('tools/reading.css')
    nav = [('method','Methodology'),('offer-cases','Worked cases'),('workpaper','Decision record'),('prompt','Copy the prompt'),('sources','Sources')]
    navigation = ''.join(f'<a href="#{key}">{label}</a>' for key,label in nav)
    # Reuse approved wordmark outlines across both themes.
    light = b64encode((ROOT / 'assets/banner-mobile-light.svg').read_bytes()).decode('ascii')
    dark = b64encode((ROOT / 'assets/banner-mobile-dark.svg').read_bytes()).decode('ascii')
    mark = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="data:image/svg+xml;base64,{dark}">'
            f'<img class="brand" src="data:image/svg+xml;base64,{light}" alt="eqwitty." width="360" height="58"></picture>')
    sections = []
    for path in PAGES:
        html = panel(path)
        if path == 'templates/decision-record.md':
            html = html.removesuffix('</section>') + copy_field('record-text','decision record',source(path)) + '</section>'
        sections.append(html)
    prompt = copy_field('prompt-text','master prompt',source('prompts/master.md'))
    notices = ''.join(f'<details><summary>{name} font notice</summary><pre>{escape(source(path))}</pre></details>'
                      for name,path in [('Space Grotesk','assets/font-notices/space-grotesk.txt'),('DM Sans','assets/font-notices/dm-sans.txt')])
    script = """document.querySelectorAll('[data-copy]').forEach(button => button.addEventListener('click', async () => {
      const key = button.dataset.copy, field = document.getElementById(key), status = document.getElementById(key + '-status');
      try { await navigator.clipboard.writeText(field.value); status.textContent = 'Copied.'; }
      catch { field.focus(); field.select(); status.textContent = 'Text selected. Use your device’s copy command.'; }
    }));"""
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Understand your valuation · eqwitty.</title><style>{css}</style></head><body>'
            f'<header id="top">{mark}<h1>Understand your valuation</h1>'
            '<p>Decide what a business price implies, when funding must arrive, and how much the owner could receive.</p>'
            f'<nav aria-label="Reading edition">{navigation}</nav></header><main>'
            + ''.join(sections) + f'<section id="prompt"><h2>Master AI prompt</h2>{prompt}</section>'
            + '<section id="input"><h2>Operating case input</h2><pre>' + escape(source('examples/operating-input.json')) + '</pre></section></main>'
            + '<footer><p>Original teaching materials by Eqwitty contributors, CC BY 4.0. Original code under MIT. Eqwitty branding reserved.</p>'
            + notices + '<a href="#top">Back to contents</a></footer>' + f'<script>{script}</script></body></html>\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('space_grotesk_bold', type=Path)
    parser.add_argument('dm_sans_regular', type=Path)
    args = parser.parse_args()
    print(build(args.space_grotesk_bold,args.dm_sans_regular),end='')
