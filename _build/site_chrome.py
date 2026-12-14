#!/usr/bin/env python3
"""Write the same sidebar navigation into every page that carries one.

Run from the repository root:  python3 _build/site_chrome.py
Add a page to PAGES and run it again; every page picks up the new link.
"""
import re, glob

PAGES = [('ceiling.html', 'ceiling'), ('curriculum.html', 'curriculum'), ('syllabi.html', 'syllabi'), ('calendar.html', 'calendar'), ('atlas.html', 'atlas'),
         ('writing.html', 'writing'), ('documentation.html', 'documentation'), ('year.html', 'the year'),
         ('studies.html', 'studies'), ('assignments.html', 'the inquiry'), ('teaching.html', 'teaching'),
         ('reference.html', 'reference'), ('pathways.html', 'pathways')]

def nav(current):
    links = '\n'.join('        <a href="%s"%s>%s</a>' % (f, ' aria-current="page"' if f == current else '', label)
                      for f, label in PAGES)
    return ('<nav class="topbar" aria-label="Studio Day">\n'
            '      <a class="mark" href="index.html">studio<br>day</a>\n'
            '      <div class="navlinks">\n' + links + '\n      </div>\n    </nav>')

TEMPLATES = {'_build/build_atlas.py': 'atlas.html', '_build/build_writing.py': 'writing.html',
             '_build/reference.template.html': 'reference.html'}
GENERATED = {'curriculum.html'}  # built from the reference template; nav set here by file name
for path in sorted(glob.glob('*.html')) + list(TEMPLATES):
    text = open(path).read()
    new, n = re.subn(r'<nav class="topbar".*?</nav>', lambda m: nav(TEMPLATES.get(path, path)), text, count=1, flags=re.S)
    if n and new != text:
        open(path, 'w').write(new); print('nav updated:', path)
