#!/usr/bin/env python3
"""Write curriculum.html from curriculum-ten-year.md.

Run from the repository root:  python3 _build/build_curriculum.py
Edit the markdown, not the page.
"""
import re, html

src = open('curriculum-ten-year.md').read().split('\n')
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: '<a class="inline" href="%s"%s>%s</a>' % (m.group(2), '' if not m.group(2).startswith('http') else ' target="_blank" rel="noopener"', m.group(1)), s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', s)
    return s.replace('<code>curriculum-v3.md</code>', '<a class="inline" href="curriculum-v3.md">curriculum-v3.md</a>')

out, i, note = [], 0, ''
while i < len(src):
    l = src[i]
    if l.startswith('# '): i += 1; continue
    if l.startswith('*') and l.endswith('*') and not note: note = inline(l.strip('*')); i += 1; continue
    if l.startswith('## '): out.append('      <h2 id="%s">%s</h2>' % (re.sub(r'[^a-z0-9]+', '-', l[3:].lower()).strip('-'), inline(l[3:]))); i += 1; continue
    if l.startswith('|'):
        rows = []
        while i < len(src) and src[i].startswith('|'):
            rows.append([c.strip() for c in src[i].strip().strip('|').split('|')]); i += 1
        head, body = rows[0], rows[2:]
        wide = ' class="wide"' if len(head) > 4 else ''
        out.append('      <div class="tablewrap"><table%s>\n        <thead><tr>%s</tr></thead>\n        <tbody>\n%s\n        </tbody>\n      </table></div>' % (
            wide, ''.join('<th>%s</th>' % inline(c) for c in head),
            '\n'.join('          <tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in r) for r in body)))
        continue
    if re.match(r'(- |\d+\. )', l):
        tag = 'ul' if l.startswith('- ') else 'ol'
        items = []
        while i < len(src) and re.match(r'(- |\d+\. )', src[i]):
            items.append('        <li>%s</li>' % inline(re.sub(r'^(- |\d+\. )', '', src[i]))); i += 1
        out.append('      <%s>\n%s\n      </%s>' % (tag, '\n'.join(items), tag)); continue
    if l.strip(): out.append('      <p>%s</p>' % inline(l))
    i += 1

page = open('_build/reference.template.html').read()
page = page.replace('<title>Reference · Studio Day</title>', '<title>Curriculum · Studio Day</title>')
page = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="The ten-year curriculum, 2026 to 2036: drawing and painting, the creative process, art history by writing, and the doctoral doors." />', page)
page = re.sub(r'<header class="hero">.*?</header>', lambda m: '''<header class="hero">
      <p class="eyebrow"><span>Curriculum</span><span class="status">2026 to 2036</span></p>
      <h1>Ten years, <em>four strands</em></h1>
      <p class="lede">%s</p>
    </header>''' % note, page, flags=re.S)
page = re.sub(r'<section class="essay wide">.*?</section>\s*<section class="essay">.*?</section>',
              lambda m: '<section class="essay wide curriculum">\n' + '\n'.join(out) + '\n    </section>', page, flags=re.S)
page = page.replace('<a href="reference.html" aria-current="page">', '<a href="reference.html">').replace('<a href="curriculum.html">', '<a href="curriculum.html" aria-current="page">')
open('curriculum.html', 'w').write(page)
print('curriculum.html written')
