#!/usr/bin/env python3
"""Write syllabi.html from _build/syllabi.source.html (the twenty syllabi).

Run from the repository root:  python3 _build/build_syllabi.py
Edit the source file, not the page. Each syllabus keeps its heading id, which
curriculum.html links to.
"""
import re
src = open('_build/syllabi.source.html').read()
src = re.sub(r'<h1[^>]*>.*?</h1>\s*', '', src, count=1, flags=re.S)
lede = re.search(r'<p>(.*?)</p>', src, re.S).group(1)
src = src.replace('<p>' + lede + '</p>', '', 1)
heads = re.findall(r'<h2 id="([^"]+)">(\d+\. [^<]+)</h2>', src)
toc = ('<ol class="syl-toc">\n' + '\n'.join(
    '        <li><a class="inline" href="#%s">%s</a></li>' % (i, t.split('. ', 1)[1]) for i, t in heads) + '\n      </ol>')
src = re.sub(r'<pre><code class="language-toc"></code></pre>', toc, src)
src = src.replace('<table>', '<div class="tablewrap"><table class="wide">').replace('</table>', '</table></div>')
src = re.sub(r'<li><p>(.*?)</p></li>', r'<li>\1</li>', src, flags=re.S)
src = re.sub(r'<h2 id="(\d+-[^"]+)">', r'<h2 id="\1" class="syl">', src)

page = open('_build/reference.template.html').read()
page = page.replace('<title>Reference · Studio Day</title>', '<title>Syllabi · Studio Day</title>')
page = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="A self-led syllabus for each of the twenty courses in the ten-year curriculum." />', page)
page = re.sub(r'<header class="hero">.*?</header>', lambda m: '''<header class="hero">
      <p class="eyebrow"><span>Syllabi</span><span class="status">Twenty courses, January 2027 to November 2036</span></p>
      <h1>One course a semester, <em>each with its own map</em></h1>
      <p class="lede">%s The order and the reasons are on the <a class="inline" href="curriculum.html#the-curriculum-as-twenty-courses">Curriculum</a> page.</p>
    </header>''' % lede, page, flags=re.S)
page = re.sub(r'<section class="essay wide">.*?</section>\s*<section class="essay">.*?</section>',
              lambda m: '<section class="essay wide curriculum syllabi">\n' + src + '\n    </section>', page, flags=re.S)
page = page.replace('<a href="reference.html" aria-current="page">', '<a href="reference.html">').replace('<a href="syllabi.html">', '<a href="syllabi.html" aria-current="page">')
open('syllabi.html', 'w').write(page)
print('syllabi.html written:', len(heads), 'syllabi')
