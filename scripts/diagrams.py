"""Generate paired command diagrams and a compact, shared reader vocabulary."""
import argparse
from collections import Counter
from functools import lru_cache
from html import escape
import re
import unicodedata
import xml.etree.ElementTree as ET
from sources import ROOT, records
from lessons import worked
from timelines import scripts, strip, selected
from sketches import vocabulary, path, box, text, arrow, BLUE, INK, TEAL, WHITE

KINDS = {'logic', 'file', 'time', 'flow', 'inspect', 'cycle', 'proof'}
SOURCES = ('visual-abc9', 'visual-algorithms', 'visual-interfaces')
FONT = 'Segoe UI,Microsoft YaHei,PingFang SC,Arial,sans-serif'


def read_rows(source, columns):
    for line in (ROOT/'data'/(source+'.tsv')).read_text(encoding='utf-8-sig').splitlines():
        if not line.strip() or line.startswith('# '):
            continue
        cells = [v.strip() for v in line.split('\t')]
        if len(cells) != columns:
            raise ValueError((source, line))
        yield cells


@lru_cache(maxsize=1)
def library():
    pages = {r['id']: r for r in records('catalog')}
    existing = {k for k,r in pages.items() if r['tier']=='A'}
    diagrams, skipped, cases, artwork = {}, {}, {}, {}
    drawings = list(read_rows('diagram-art', 4))
    art, charts = vocabulary({name for _, *triple in drawings for name in triple})
    for key, first, middle, last in drawings:
        assert key not in artwork and {first,middle,last} <= art.keys(), (key, first, middle, last)
        artwork[key] = [first, middle, last]
    for source in SOURCES:
        for key, kind, en, zh, note, note_zh in read_rows(source, 6):
            assert key in pages and key not in existing|diagrams.keys()|skipped.keys(), key
            if kind == 'skip':
                assert en in ('','-') and zh in ('','-') and note not in ('','-') and note_zh not in ('','-'), key
                skipped[key] = (note, note_zh)
                continue
            labels = [en.split('|'), zh.split('|')]
            notes = ['' if n=='-' else n for n in (note, note_zh)]
            assert kind in KINDS and all(len(row)==3 and all(row) for row in labels), key
            assert en != zh and not re.search('[一-鿿]', en + note), key
            assert bool(notes[0]) == bool(notes[1]), key
            diagrams[key] = dict(kind=kind, art=artwork[key], labels=labels, notes=notes)
    assert len(diagrams)==786 and len(skipped)==30 and len(existing)==11
    for lang in range(2):
        assert len({tuple(d['labels'][lang]) for d in diagrams.values()})==len(diagrams)
    assert diagrams.keys()==artwork.keys(), artwork.keys()-diagrams.keys()
    assert existing|diagrams.keys()|skipped.keys()==pages.keys(), pages.keys()-existing-diagrams.keys()-skipped.keys()
    for key, a, b, ea, za, eb, zb in read_rows('diagram-cases', 7):
        assert key not in cases and a != b and ea != eb and za != zb and all([a,b,ea,za,eb,zb]), key
        cases[key] = [[a, b], [ea, eb], [za, zb]]
    assert cases.keys()=={k for k,v in pages.items() if v['examples']=='2'}-existing
    assert cases.keys() <= diagrams.keys()
    for key, flow in scripts(pages).items():
        diagrams[key]['flow'] = flow
        diagrams[key]['flowMark'] = selected(flow)
    for key, case in cases.items():
        base = worked(key, False)
        if base:
            diagrams[key]['comparison'] = [base, worked(key, True)]
            diagrams[key]['options'] = case[0]
    used = {icon for row in artwork.values() for icon in row}
    assert charts.keys()==cases.keys()
    assert all(left != right for left, right in charts.values())
    assert len(set(map(tuple, artwork.values())))==len(artwork), 'Repeated drawing sequence'
    return dict(pages=diagrams, cases=cases, charts=charts, art={k:art[k] for k in sorted(used)})


def wrap(s, width):
    """Conservative text advances in ems, allowing a break between CJK characters."""
    def advance(c):
        if unicodedata.east_asian_width(c) in 'WF':
            return 1.06
        if c in ' .ilI,;:|!()[]':
            return .37
        if c in 'wMWm@%&' or ord(c)>127:
            return .95
        return .74 if c.isupper() else .62
    groups = re.findall(r'[A-Za-z0-9_.%&+\-]+|.', s)
    lines, line = [], ''
    for token in groups:
        if sum(map(advance, token)) > width:
            for c in token:
                if sum(map(advance, line+c)) > width:
                    lines.append(line.strip())
                    line = ''
                line += c
            continue
        if line and sum(map(advance, line + token)) > width and token not in '。，、：,.)）':
            lines.append(line.strip())
            line = ''
        line += token if line else token.lstrip()
    return lines + ([line.strip()] if line.strip() else [])


def caption(row, i):
    if 'comparison' in row:
        question, note, *_ = row['comparison'][i]
        return question+' '+note
    return ' → '.join(row['labels'][i]) + (' · '+row['notes'][i] if row['notes'][i] else '')


def paired(row, i):
    question, note, left, right = row['comparison'][i]
    titles = wrap(question, 36)
    notes = wrap(note, 41)
    start = 20 + len(titles)*24
    height = start + 224 + len(notes)*20
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 702 {height}" '
           f'font-family="{FONT}" role="img">', '<title>'+escape(caption(row,i))+'</title>',
           box(1,1,700,height-2,'#d5e3f0','#f7faff',14)]
    for j, line in enumerate(titles):
        svg.append(text(351,29+j*24,line,INK,17,700))
    for x, label, chart in zip((180,522),row['options'],(left,right)):
        svg += [box(x-164,start,328,198,'#dce6f2',WHITE,9),
                text(x,start+24,label,BLUE,16,700),
                f'<g transform="translate({x-155} {start+33})">'+chart+'</g>']
    for j, line in enumerate(notes):
        svg.append(text(351,start+222+j*20,line,INK,14,500))
    return '\n'.join(svg+['</svg>', ''])


def vector(key, i):
    data = library()
    row = data['pages'][key]
    if 'comparison' in row:
        return paired(row,i)
    if 'flow' in row:
        chart, size = strip(row['flow'],i)
        notes = wrap(row['notes'][i] or caption(row,i), 41)
        h = 63 + size + 20*len(notes)
        name = ('脚本顺序' if i else 'Script order')+'  ·  abc.rc'
        head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 702 {h}" font-family="{FONT}" role="img">'
        return '\n'.join([head, '<title>'+escape(caption(row,i))+'</title>',
                         box(1,1,700,h-2,'#d5e3f0',WHITE,14),text(351,28,name,INK,16),
                         '<g transform="translate(8 40)">'+chart+'</g>',
                         *(text(351,60+size+j*20,line,INK,14,500) for j,line in enumerate(notes)),
                         '</svg>',''])
    lines = [wrap(l, 12.6) for l in row['labels'][i]]
    notes = wrap(row['notes'][i], 43)
    bottom = 124 + max(map(len, lines))*21
    height = bottom + 16 + (19*len(notes)+22 if notes else 0)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 702 {height}" '
           f'font-family="{FONT}" role="img">', '<title>'+escape(caption(row,i))+'</title>',
           box(1, 1, 700, height-2, '#d5e3f0', '#f7faff', 14)]
    for n, label in enumerate(lines):
        x = 121 + 230*n
        color = TEAL if n==2 else BLUE
        svg += [box(x-103, 13, 206, bottom-13, '#dce6f2', WHITE, 10),
                text(x-83, 34, '0'+str(n+1), color, 12, 700),
                path(f'M{x-65} 30h148', '#e1eaf5', width=1.4),
                f'<g transform="translate({x-82} 37)">'+data['art'][row['art'][n]]+'</g>']
        for j, line in enumerate(label):
            svg.append(text(x, 133+j*21, line, INK, 15))
        if n<2:
            svg.append(arrow(x+108, 78, 14))
    for j, line in enumerate(notes):
        svg.append(text(351, bottom+26+j*19, line, INK, 14, 500))
    return '\n'.join(svg+['</svg>', ''])


def insert(md, key, lang):
    """Keep diagrams below the lead and out of the searchable synopsis."""
    row = library()['pages'].get(key)
    md = re.sub(r'(?m)^!\[.*?\]\(\.\./figures/'+re.escape(key)+r'\.svg\)\n\n', '', md, count=1)
    if not row:
        return md
    alt = caption(row, int(lang=='zh')).translate(str.maketrans('[]<>', '()‹›'))
    head, body = md.split('\n## ', 1)
    return head.rstrip() + '\n\n![' + alt + '](../figures/' + key + '.svg)\n\n## ' + body


def sync(write=False):
    data = library()
    catalog = records('catalog')
    expected = set(data['pages']) | {r['id'] for r in catalog if r['tier']=='A'}
    changes = 0
    def save(p, s):
        nonlocal changes
        if p.exists() and p.read_text(encoding='utf8')==s:
            return
        if not write:
            raise ValueError(f'Stale diagram or guide: {p.name}')
        p.write_text(s, encoding='utf8', newline='\n')
        changes += 1
    for i, lang in enumerate(('en','zh')):
        root = ROOT/'docs'/lang
        for item in catalog:
            key = item['id']
            if item['tier']=='A':
                continue
            guide = root/'commands'/(key+'.md')
            save(guide, insert(guide.read_text(encoding='utf8'), key, lang))
            if key in data['pages']:
                svg = vector(key, i)
                ET.fromstring(svg)
                save(root/'figures'/(key+'.svg'), svg)
        assert {p.stem for p in (root/'figures').glob('*.svg')}==expected
    print(len(expected), 'illustrated commands per language,', len(data['cases']),
          'paired cases,', changes, 'files refreshed')
    print(dict(Counter(r['kind'] for r in data['pages'].values())))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    sync(parser.parse_args().write)
