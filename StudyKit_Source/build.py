#!/usr/bin/env python3
"""Generate the complete static StudyKit site; no third-party packages needed."""
from pathlib import Path
from html import escape
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml_escape
import json, shutil, os, struct, zlib

ROOT=Path(__file__).resolve().parent
SRC=ROOT/'src'
OUT=ROOT/'dist'
CONFIG=json.loads((ROOT/'site.json').read_text())
TOOLS=json.loads((SRC/'tools.json').read_text())
DOMAIN=os.getenv('SITE_URL',CONFIG['domain']).rstrip('/')
NAME=CONFIG['name']
assert urlparse(DOMAIN).scheme=='https' and urlparse(DOMAIN).netloc and not urlparse(DOMAIN).path, 'Use an HTTPS origin, without a path'
E=lambda s:escape(str(s),quote=True)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def link(path,title): return f'<a href="{E(path)}">{E(title)}</a>'
def card(t):
    text=(t['name']+' '+t['description']+' '+t['category']).lower()
    return f'<a class="tool-card" data-search="{E(text)}" href="/{E(t["slug"])}/"><span class="chip">{E(t["category"])}</span><h3>{E(t["name"])}</h3><p>{E(t["description"])}</p><span class="card-action">Open calculator →</span></a>'
def page(title,desc,path,body,schema=None,noindex=False):
    url=DOMAIN+path
    robots='<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index,follow">'
    canonical='' if noindex else f'<link rel="canonical" href="{E(url)}">'
    structured=f'<script type="application/ld+json">{J(schema)}</script>' if schema else ''
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">{robots}{canonical}
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(NAME)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{E(url)}">
<meta name="twitter:card" content="summary"><meta name="theme-color" content="#176a49">
<link rel="icon" type="image/png" href="/favicon.png"><link rel="stylesheet" href="/assets/styles.css">
{structured}<script defer src="/assets/app.js"></script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><nav class="wrap nav" aria-label="Main navigation"><a class="brand" href="/" aria-label="{E(NAME)} home"><span class="brand-mark" aria-hidden="true">S</span>{E(NAME)}</a><div class="nav-links"><a href="/#tools">All tools</a><a href="/about/">About</a><a href="/privacy/">Privacy</a></div></nav></header>
<main id="main" class="wrap">{body}</main>
<footer class="footer"><div class="wrap footer-inner"><div><a class="brand" href="/"><span class="brand-mark" aria-hidden="true">S</span>{E(NAME)}</a><p>Free calculators and planning tools for students.</p></div><div class="footer-links"><a href="/#tools">Tools</a><a href="/about/">About</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></div></div></footer>
</body></html>'''
def write(path, html):
    p=OUT/path
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(html,encoding='utf-8')
def crumb(name): return f'<nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / {E(name)}</nav>'
def field(f):
    key,label,default,minimum,step=f
    if step=='date':
        return f'<div class="field"><label for="{E(key)}">{E(label)}</label><input required id="{E(key)}" name="{E(key)}" type="date" value="{E(default)}"></div>'
    # Browser validation supplements the calculation checks; per-input limits are also checked in JS.
    maxs={'target':100,'revision':100,'hours':24,'scale':100}
    max_attr=f' max="{maxs[key]}"' if key in maxs else ''
    return f'<div class="field"><label for="{E(key)}">{E(label)}</label><input required id="{E(key)}" name="{E(key)}" type="number" value="{E(default)}" min="{E(minimum)}" step="{E(step)}"{max_attr}></div>'
def tool_page(t):
    name=t['name']; slug=t['slug']; path='/'+slug+'/'
    attr=f'data-tool="{E(slug)}"'
    if 'rows' in t:
        attr+=f' data-row-label="{E(t["rows"])}" data-defaults="{E(json.dumps(t["defaults"]))}"'
        inputs='''<div class="field"><label for="scale-select">Maximum grade-point scale</label><select id="scale-select"><option value="10" selected>10-point</option><option value="4">4-point</option><option value="5">5-point</option><option value="7">7-point</option></select></div><div class="grade-list" id="grade-list"></div><div class="form-actions"><button class="secondary-btn" id="add-row" type="button">+ Add row</button></div>'''
    else: inputs='<div class="fields">'+''.join(map(field,t['fields']))+'</div>'
    notes=''.join(f'<li>{E(n)}</li>' for n in t['notes'])
    faq=''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in t['faq'])
    related=[i for i in TOOLS if i['slug']!=slug and i['category']==t['category']]
    related += [i for i in TOOLS if i['slug']!=slug and i not in related]
    content=f'''{crumb(name)}<p class="eyebrow">{E(t['category'])} tool</p><h1>{E(name)}</h1><p class="page-lead">{E(t['description'])}</p>
<div class="calculator-layout"><section class="panel" aria-label="Calculator"><h2>Enter your details</h2><form id="calculator" {attr} novalidate>{inputs}<div class="form-actions"><button class="button" type="submit">Calculate</button><button class="secondary-btn" type="button" id="reset">Reset</button></div><p class="notice">Your entries stay in your browser.</p></form><noscript><p>Enable JavaScript to use this calculator. The formula and example below work without JavaScript.</p></noscript></section>
<section class="panel result" id="result" aria-live="polite" aria-atomic="true"><h2>Your result</h2><div class="result-value" id="result-value">—</div><p class="result-detail" id="result-detail">Enter values to calculate.</p></section></div>
<div class="article"><section><h2>How this calculator works</h2><p>{E(t['intro'])}</p><div class="formula">{E(t['formula'])}</div><h2>Worked example</h2><p>{E(t['example'])}</p><h2>Things to keep in mind</h2><ul>{notes}</ul></section><aside><h2>Common questions</h2>{faq}</aside></div><section class="section"><h2>More student tools</h2><div class="grid">{''.join(card(i) for i in related[:3])}</div></section>'''
    schema={"@context":"https://schema.org","@graph":[{"@type":"WebApplication","name":name,"url":DOMAIN+path,"description":t['description'],"applicationCategory":"EducationalApplication","operatingSystem":"Web browser","offers":{"@type":"Offer","price":"0","priceCurrency":"INR"},"isAccessibleForFree":True},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":name,"item":DOMAIN+path}]}]}
    return page(name+' | '+NAME,t['description'],path,content,schema)
def favicon():
    # Small PNG icon drawn directly to avoid runtime dependencies.
    w=h=64
    def pix(x,y):
        # dark green background, a simple white stepped S mark
        white=(15<=x<49 and 13<=y<22) or (15<=x<24 and 13<=y<34) or (15<=x<49 and 28<=y<37) or (40<=x<49 and 29<=y<51) or (15<=x<49 and 43<=y<51)
        return (245,253,248) if white else (23,106,73)
    data=b''.join(b'\0'+bytes(v for x in range(w) for v in pix(x,y)) for y in range(h))
    chunk=lambda typ,b:struct.pack('!I',len(b))+typ+b+struct.pack('!I',zlib.crc32(typ+b)&0xffffffff)
    (OUT/'favicon.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('!2I5B',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(data))+chunk(b'IEND',b''))
def build():
    if OUT.exists():shutil.rmtree(OUT)
    (OUT/'assets').mkdir(parents=True)
    shutil.copy(SRC/'styles.css',OUT/'assets/styles.css')
    shutil.copy(SRC/'app.js',OUT/'assets/app.js')
    favicon()
    homepage=f'''<section class="hero"><div><p class="eyebrow">Student toolkit</p><h1>Make every study decision a little easier.</h1><p>Calculate attendance, marks and grade averages, plan your revision, and track the days until your next exam. Free tools that work right in your browser.</p><a class="button" href="#tools">Explore all tools</a></div><div class="preview" aria-label="Sample attendance result"><div class="preview-label">Example attendance result</div><div class="preview-value">82%</div><div class="preview-track"><div class="preview-fill"></div></div><p class="preview-small">Above a sample 75% target</p></div></section>
<section class="section" id="tools"><div class="section-head"><div><h2>All student tools</h2><p>Choose a calculator or search by topic.</p></div><div class="search"><label for="tool-search">Find a tool</label><input id="tool-search" type="search" placeholder="Search attendance, CGPA…" autocomplete="off"></div></div><div class="grid">{''.join(card(t) for t in TOOLS)}</div><p class="no-results" id="no-results" hidden>No tools match your search. Try a different keyword.</p></section><section class="section"><h2>Built for everyday student life</h2><div class="feature"><div><h3>Quick answers</h3><p>Enter a few numbers and get a clear result.</p></div><div><h3>Learn the formula</h3><p>Every tool includes the calculation method and an example.</p></div><div><h3>Private by design</h3><p>Calculations run on your device with no account needed.</p></div></div></section>'''
    write('index.html',page('Free Student Calculators & Study Tools | '+NAME,'Free attendance, marks percentage, SGPA, CGPA and study planning calculators for students. Learn formulas and plan your next exam.','/',homepage,{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":DOMAIN+'/',"description":CONFIG["tagline"]}))
    for t in TOOLS:write(t['slug']+'/index.html',tool_page(t))
    infos={
        'about':('About StudyKit','Learn about StudyKit, a free collection of student calculators and planning tools.','<p>StudyKit helps students calculate attendance, marks, grade averages and study time with straightforward, browser-based tools.</p><h2>How we calculate results</h2><p>Each calculator explains its formula and includes an example. Academic policies vary, so use your official institution rules for requirements and grading scales.</p><h2>Why these tools are free</h2><p>The calculators use simple local computations without requiring an account or paid service. The goal is to make useful student tools easily accessible.</p>'),
        'privacy':('Privacy policy','How StudyKit handles calculator entries and website data.','<p>StudyKit is designed so calculator inputs and results are computed on your device. The current version does not send those entries to a server, require an account, or set application cookies.</p><h2>Hosting and technical data</h2><p>The hosting provider may handle technical request information, such as IP addresses and browser details, to deliver and protect the site. See the hosting provider’s privacy information for its practices.</p><h2>Advertising and analytics</h2><p>This version does not include third-party advertising tags or analytics scripts. If those are added in the future, this policy must be updated to reflect the actual data practices and any required consent controls.</p>'),
        'terms':('Terms of use','Understand the limitations of StudyKit calculators and planning tools.','<p>StudyKit provides general student calculations and planning estimates for informational use. Results are not official academic records, eligibility determinations or certification.</p><h2>Accuracy and institution rules</h2><p>Check your university’s official attendance, grading and examination policies. Different formulas, rounding methods and course rules can produce different results.</p><h2>Use of the tools</h2><p>Use the tools responsibly and verify significant decisions against the relevant official information. The website may be revised as tools are improved.</p>')
    }
    for slug,(name,desc,body) in infos.items():
        write(slug+'/index.html',page(name+' | '+NAME,desc,'/'+slug+'/',f'{crumb(name)}<article class="prose"><h1>{E(name)}</h1>{body}</article>'))
    write('404.html',page('Page not found | '+NAME,'The requested page was not found.','/404.html','<div class="prose"><h1>Page not found</h1><p>That tool or page may have moved. Browse the available calculators from the homepage.</p><a class="button" href="/">Go to homepage</a></div>',noindex=True))
    urls=['/']+['/'+t['slug']+'/' for t in TOOLS]+['/'+i+'/' for i in infos]
    write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+xml_escape(DOMAIN+p)+'</loc></url>\n' for p in urls)+'</urlset>\n')
    write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+DOMAIN+'/sitemap.xml\n')
    write('_headers','''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'; object-src 'none'

/assets/*
  Cache-Control: public, max-age=3600
''')
    print(f'Generated {len(urls)} indexable pages in {OUT}')
if __name__=='__main__':build()
