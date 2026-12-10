import re, subprocess, json, sys, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
md = open(src, encoding='utf-8-sig').read()
L = md.split('\n'); res = []; insyn = False
for l in L:
    m = re.match(r'^(#{2,3}) (.*)$', l)
    if m:
        h, t = m.groups(); i = None
        if h == '##':
            insyn = t.startswith('Synthèse')
            if insyn: i = 'synthese'
            elif t.startswith('Introduction'): i = 'introduction'
            elif t.startswith('Conclusion'): i = 'conclusion'
            elif t.startswith('Glossaire'): i = 'glossaire'
            else:
                p = re.match(r'Partie (\d+)\.', t)
                if p: i = 'partie-' + p.group(1)
        else:
            s = re.match(r'(\d+)\.(\d+) ', t); n = re.match(r'(\d+)\. ', t)
            if s: i = f'section-{s.group(1)}-{s.group(2)}'
            elif insyn and n: i = 'synthese-' + n.group(1)
            elif insyn and t.startswith('Ce qui est'): i = 'synthese-statut'
            elif insyn and t.startswith('Les options'): i = 'synthese-options'
            elif t.startswith('Sigles'): i = 'sigles'
        if i: l = f'{h} {t} {{#{i}}}'
    l = re.sub(r'@@IMG:([\w-]+)@@', lambda m: f'![](img/{m.group(1)}.webp)', l)
    res.append(l)
md2 = '\n'.join(res)
html = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html5', '--wrap=none'], input=md2, capture_output=True, text=True, check=True).stdout
# glossary: section references become links
def gl(m):
    refs = re.sub(r'(\d+)\.(\d+)', lambda r: f'<a href="#section-{r.group(1)}-{r.group(2)}" data-sec="section-{r.group(1)}-{r.group(2)}">{r.group(0)}</a>', m.group(0))
    return refs
a = html.find('id="glossaire"')
if a > 0:
    html = html[:a] + re.sub(r'\((\d+\.\d+(?:[ ,;et]+\d+\.\d+)*)\)', gl, html[a:])
html = html.replace('<img ', '<img loading="lazy" ')
# dimensions des images, pour que la page ne bouge pas pendant leur chargement
try:
    from PIL import Image as _I
    def _dims(m):
        t=m.group(0); s=re.search(r'src="([^"]+)"',t)
        if not s or 'width=' in t: return t
        try: w,h=_I.open(os.path.join(os.path.dirname(os.path.abspath(out)),'..',s.group(1))).size
        except Exception: return t
        return t.replace('<img ',f'<img width="{w}" height="{h}" ',1)
    html = re.sub(r'<img [^>]*>', _dims, html)
except ImportError:
    pass
# typographie française : espaces fines insécables dans le texte (hors balises)
def fr(t):
    t = re.sub(r'[ \u00a0]([;:!?»])', '\u202f\\1', t)
    t = re.sub(r'«[ \u00a0]', '«\u202f', t)
    t = re.sub(r'(\d) (%|€|Md€)', '\\1\u00a0\\2', t)
    return t
html = re.sub(r'>([^<]+)<', lambda m: '>' + fr(m.group(1)) + '<', html)
open(out, 'w', encoding='utf-8').write(html)
# metadata
fm = dict(re.findall(r'^(\w+): "(.*)"$', md.split('---')[1], re.M))
syn = re.search(r'## Synthèse\n\n\*\*(.+?)\*\*', md).group(1)
keys = re.findall(r'^### \d+\. (.*)$', md.split('## Introduction')[0], re.M)
parts = re.findall(r'^## Partie (\d+)\. (.*)$', md, re.M)
words = len(re.sub(r'\[\^\d+\]:.*', '', md).split())
print(json.dumps({'fm': fm, 'lead': syn, 'keys': keys, 'parts': parts, 'words': words}, ensure_ascii=False, indent=1))
