#!/usr/bin/env python3
"""Builds the portfolio pages from tools/site/. Run: python3 tools/build_site.py"""
import json, re, shutil
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'tools' / 'site'
P = json.loads((SRC / 'projects.json').read_text())
EMAIL = (SRC / 'email.html').read_text().strip()
STARS = (SRC / 'stars.html').read_text()
LINKEDIN = 'https://www.linkedin.com/in/nicoleneutzling'
MAILTO = re.search(r'href="([^"]+)"', EMAIL).group(1)
BY = {p['id']: p for p in P}
CATS = [('tech', 'AI, technology and innovation'), ('strategy', 'Learning strategy and organizational development'), ('health', 'Healthcare and professional learning')]
NAV = [('work', 'Work'), ('capabilities', 'Capabilities'), ('about', 'About'), ('contact', 'Contact')]


def size(src):
    from PIL import Image
    return Image.open(ROOT / src).size


def img(s, lazy=True):
    w, h = size(s['src'])
    return f'<img src="{s["src"]}" width="{w}" height="{h}" alt="{e(s["alt"])}"{" loading=lazy" if lazy else ""}>'


def header(cur=''):
    nav = ''.join(f'<a href="{k}.html"{" aria-current=page" if k == cur else ""}>{t}</a>' for k, t in NAV)
    return f'<header class="top"><div class="grid"><a class="brand" href="index.html">Nicole Neutzling</a><nav aria-label="Main">{nav}</nav></div></header>'


def links(ls):
    return ''.join(f'<a href="{e(l["url"])}">{e(l["label"])}</a>' for l in ls)


def project(p, small=False):
    href = p['id'] + '.html'
    shot = f'<a class="shot" href="{href}" tabindex="-1" aria-hidden="true">{img(p["shots"][0])}</a>'
    head = f'<h3><a href="{href}">{e(p["title"])}</a></h3><p class="sub">{e(p["sub"])}</p>'
    nav = f'<p class="links"><a href="{href}" aria-label="Read the case study: {e(p["title"])}">Read the case study</a>{links(p["links"][:1]) if p["links"] and p["links"][0]["url"].startswith("courses/") else ""}</p>'
    if small:
        return f'<article class="grid project small {p["cat"]}">{shot}<div>{head}<p class="out">{e(p["outcome"])}</p><p>{e(p["desc"])}</p>{nav}</div></article>'
    return f'<article class="grid project {p["cat"]}">{shot}<div class="t">{head}<p>{e(p["desc"])}</p></div><div class="o"><p class="out">{e(p["outcome"])}</p>{nav}</div></article>'


def contact(tag='h2'):
    return f'''<section class="band contact" id="contact"><div class="grid"><div class="a6"><{tag}>Have a project in mind?</{tag}></div>
<div class="b6"><p class="who">{EMAIL}</p><p class="in"><a href="{LINKEDIN}">LinkedIn</a></p><p>Get in touch to talk about a project or an opportunity.</p></div></div></section>'''


def page(name, title, desc, body, cur='', top=True, end=True):
    og = 'https://www.nicoleneutzling.com/'
    html = f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{og}{'' if name == 'index' else name + '.html'}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og}icons/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="icons/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#141d35">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&amp;family=Plus+Jakarta+Sans:wght@400..700&amp;display=swap">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(cur) if top else ''}
<main id="main">
{body}
</main>
{contact() if end else ''}
<footer class="foot"><div class="grid"><span class="full">© 2026 Nicole Neutzling</span></div></footer>
</body>
</html>
'''
    (ROOT / f'{name}.html').write_text(html)


# Home
page('index', 'Nicole Neutzling, learning designer', 'Designing better ways to learn, work and solve complex problems. Case studies and playable demos.', f'''<section class="hero">{STARS}{header()}
<div class="band"><div class="grid"><div class="a10"><p class="label">LEARNING STRATEGY · AI · TECHNOLOGY</p><h1>Designing better ways to learn, work and solve complex problems.</h1>
<p class="actions"><a class="button" href="work.html">See my work</a><a href="{MAILTO}">Email me</a></p></div></div></div></section>
<section class="band intro"><div class="grid"><p class="a10">I design and build human-centred learning experiences, AI-enabled applications and digital learning systems that turn complex information into practical capability. From learning strategy and program design to custom assessment tools and AI-powered workflows, I bring together instructional design, technology and creative problem-solving.</p></div></section>
<section class="band" id="work" style="padding-top:0"><div class="grid"><h2 class="full">Featured projects</h2></div>
{project(BY['ai-assessment'])}{project(BY['larch-and-lichen'])}{project(BY['real-estate-development'])}
<div class="grid" style="margin-top:72px"><p class="full"><a class="more" href="work.html">See all eight projects</a></p></div></section>
<section class="band tint"><div class="grid pillars"><h2 class="full">What I bring</h2>
<div class="p1"><h3>Strategic thinking</h3><p>Diagnosing learning problems and designing solutions.</p></div>
<div class="p2"><h3>Technical capability</h3><p>Building custom digital learning and AI-enabled applications.</p></div>
<div class="p3"><h3>People and collaboration</h3><p>Bringing SMEs, stakeholders and learners together to deliver effective programs.</p></div></div></section>''', top=False)

# Selected work
cats = ''
for k, t in CATS:
    cats += f'<section class="band cat {k}"><div class="grid"><h2 class="full">{t}</h2></div>' + ''.join(project(p, small=k == 'health') for p in P if p['cat'] == k) + '</section>'
page('work', 'Selected work | Nicole Neutzling', 'Five featured case studies and three supporting projects in learning design, AI and technology.', f'<div class="page-head"><div class="grid"><h1 class="full">Selected work</h1></div></div>{cats}', 'work')

# Case studies
for i, p in enumerate(P):
    story = ''
    for s in p['sections']:
        story += (f'<h2>{e(s["h"])}</h2>' if s['h'] else '') + ''.join(f'<p>{e(x)}</p>' for x in s['paras'])
        if s['items']:
            story += '<ul class="built">' + ''.join(f'<li>{e(x)}</li>' for x in s['items']) + '</ul>'
    story += f'<h2>{"Where it stands" if p["id"] in ("trip-leader", "larch-and-lichen", "bow-valley") else "The result"}</h2><p>{e(p["result"])}</p>'
    see = f'<dt>See it</dt><dd>{links(p["links"])}</dd>' if p['links'] else ''
    first, rest = p['shots'][0], p['shots'][1:]
    fig = lambda s, lazy=True: f'<figure class="full"><div class="shot">{img(s, lazy)}</div><figcaption>{e(s["label"])}</figcaption></figure>'
    nxt = P[(i + 1) % len(P)]
    page(p['id'], f'{p["title"]} | Nicole Neutzling', p['desc'], f'''<article class="case {p['cat']}"><div class="page-head"><div class="grid"><div class="a10"><h1>{e(p['title'])}</h1><p class="sub">{e(p['sub'])}</p></div>{fig(first, False)}</div></div>
<div class="grid body"><aside><p class="out">{e(p['outcome'])}</p><dl><dt>Tools and methods</dt><dd>{e(p['tools'])}</dd>{see}</dl></aside><div class="story">{story}</div></div>
<div class="grid">{''.join(fig(s) for s in rest)}</div></article>
<nav class="next" aria-label="More work"><div class="grid"><p class="a8"><span>Next project</span><br><a class="out" href="{nxt['id']}.html">{e(nxt['title'])}</a></p><p class="full"><a class="more" href="work.html">All projects</a></p></div></nav>''', 'work')

# Capabilities
C = [('Learning strategy', 'Working out what people need to be able to do, and what a program should become. For REDI Canada, I evaluated the existing courses and recommended what to improve next.', 'real-estate-development'),
     ('AI-enabled development', 'Using AI to design and build faster, with a person checking the work before learners see it. In Larch and Lichen, AI helps with drafting, illustration and audio.', 'larch-and-lichen'),
     ('Custom applications', 'Building the tool when authoring software can’t. The PMP Application Builder gives learners live feedback on their project descriptions.', 'ai-assessment'),
     ('Assessment engineering', 'Full-length exams, question banks and scoring by domain. The PMP simulator has 180 questions and the CAPM simulator has 150.', 'ai-assessment'),
     ('Program design', 'Turning many courses and contributors into one program. At AbSPORU, I designed a suite of modules with researchers and patient partners.', 'absporu'),
     ('Learning technology', 'Storyline, Rise, SCORM and LMS delivery, plus accessible builds for the web. Mountains of the Bow Valley started in Storyline and now runs in any browser.', 'bow-valley')]
rows = ''.join(f'<div class="row"><h2>{t}</h2><div class="d"><p>{d}</p><a href="{k}.html">{e(BY[k]["title"])}</a></div></div>' for t, d, k in C)
page('capabilities', 'Capabilities | Nicole Neutzling', 'Learning strategy, AI-enabled development, custom applications, assessment engineering, program design and learning technology.', f'''<div class="page-head"><div class="grid"><h1 class="full">Capabilities</h1></div></div>
<section class="band"><div class="grid caps">{rows}</div></section>
<section class="band tint"><div class="grid pillars"><h2 class="p1">Skills and tools</h2><div class="p2"><h3>Design</h3><ul class="dots"><li>Needs analysis</li><li>SME consultation</li><li>Storyboarding</li><li>Style guides</li><li>Scenario writing</li><li>Assessment design</li><li>Accessibility (WCAG)</li><li>Learning science</li><li>AI-supported development</li><li>Program evaluation</li></ul></div><div class="p3"><h3>Tools</h3><ul class="dots"><li>Articulate Storyline and Rise</li><li>JavaScript</li><li>Claude Code</li><li>Claude Design</li><li>ChatGPT</li><li>Canva</li><li>Adobe Premiere and Photoshop</li><li>SCORM</li><li>LMS platforms</li></ul></div></div></section>''', 'capabilities')

# About
about = (SRC / 'about.html').read_text()
page('about', 'About | Nicole Neutzling', 'Learning designer. Technology enthusiast. Strategic problem-solver.', about.replace('{{portrait}}', img(dict(src='images/profile-watermark.webp', alt='Illustrated portrait of Nicole Neutzling'), False)), 'about')

# Contact
page('contact', 'Contact | Nicole Neutzling', 'Email or LinkedIn, for projects and opportunities.', contact('h1'), 'contact', end=False)

shutil.copy(SRC / 'site.css', ROOT / 'assets' / 'site.css')
