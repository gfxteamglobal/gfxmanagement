# -*- coding: utf-8 -*-
"""Generates legal/<slug>/index.html for every document in legal_content.py.
Usage (from the site root):  python3 tools/build_legal.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from legal_content import DOCS, VERSION, UPDATED, APPROVED, EMAIL

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
esc = lambda s: s.replace("&", "&amp;")

GTAG = """<!-- Google tag -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-T4RZ45HM"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>"""

SOCIALS = '''<div class="socials mini" aria-label="Social links"><a class="soc ig" href="https://www.instagram.com/fxkaveeja/" target="_blank" rel="noopener" aria-label="Instagram"><span class="si"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2" fill="none" stroke="#fff" stroke-width="1.9"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="#fff" stroke-width="1.9"/><circle cx="17.2" cy="6.8" r="1.25" fill="#fff"/></svg></span></a><a class="soc tg" href="https://t.me/fxkaveeja" target="_blank" rel="noopener" aria-label="Telegram"><span class="si"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M9.04 15.6l-.37 4.06c.53 0 .76-.23 1.04-.5l2.5-2.4 5.18 3.8c.95.52 1.62.25 1.88-.88l3.4-15.9c.3-1.4-.5-1.95-1.43-1.6L1.3 10.1c-1.36.53-1.34 1.3-.23 1.64l5.1 1.6 11.84-7.46c.56-.34 1.07-.15.65.2z"/></svg></span></a><a class="soc dc" href="https://discord.gg/pNTEeUMAj" target="_blank" rel="noopener" aria-label="Discord"><span class="si"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z"/></svg></span></a></div>'''

SCRIPT = """<script src="../../assets/brand.js"></script>
<script>
(function(){
  var toc=document.getElementById('toc');
  if(toc&&matchMedia('(max-width:900px)').matches)toc.removeAttribute('open');
  var links=[].slice.call(document.querySelectorAll('.toc a'));
  if(!links.length||!('IntersectionObserver' in window))return;
  var spy=new IntersectionObserver(function(es){es.forEach(function(x){
    if(!x.isIntersecting)return;
    links.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+x.target.id);});
  });},{rootMargin:'-20% 0px -70% 0px'});
  document.querySelectorAll('.doc section[id]').forEach(function(s){spy.observe(s);});
  GFX.logos.then(function(){var f=document.querySelector('footer .gfx');if(!f)return;f.style.visibility='hidden';
    new IntersectionObserver(function(es,o){if(es[0].isIntersecting){f.style.visibility='';o.disconnect();}},{threshold:.5}).observe(f);});
})();
</script>"""


def block(b):
    k = b[0]
    if k == "p":   return f"<p>{b[1]}</p>"
    if k == "h3":  return f"<h3>{b[1]}</h3>"
    if k in ("ul", "ol"):
        return f"<{k}>" + "".join(f"<li>{i}</li>" for i in b[1]) + f"</{k}>"
    if k == "raw": return b[1]
    raise ValueError(k)


def callout(c):
    kind, title, paras = c
    return f'<div class="callout {kind}" role="note"><h2>{title}</h2>' + "".join(f"<p>{p}</p>" for p in paras) + "</div>"


def legal_list(cur=None, cls=""):
    out = []
    for d in DOCS:
        a = ' aria-current="page"' if d["slug"] == cur else ""
        out.append(f'<a href="../{d["slug"]}/"{a}>{esc(d["nav"])}</a>')
    return out


def page(i, d):
    n = len(DOCS)
    secs, toc = [], []
    for k, s in enumerate(d["sections"], 1):
        num = f"{k:02d}"
        sid = f"s{num}"
        toc.append(f'<li><a href="#{sid}"><i>{num}</i><span>{s["h"]}</span></a></li>')
        secs.append(f'<section id="{sid}"><h2><span class="no">{num}</span>{s["h"]}</h2>' + "".join(block(b) for b in s["b"]) + "</section>")

    callouts = ""
    if not APPROVED:
        callouts += "".join(callout(c) for c in d["callouts"] if c[0] == "draft")
    callouts += "".join(callout(c) for c in d["callouts"] if c[0] != "draft")

    status = "" if APPROVED else '<span><b>Status:</b> Draft, pending approval</span>'
    robots = "" if APPROVED else '<meta name="robots" content="noindex, nofollow">\n'
    title = f'{esc(d["nav"])} | GFX Trading'

    prev = DOCS[i - 1] if i > 0 else None
    nxt = DOCS[i + 1] if i < n - 1 else None
    pn = (f'<a href="../{prev["slug"]}/" rel="prev"><small>Previous document</small><b>&larr; {esc(prev["nav"])}</b></a>' if prev else '<a class="none" aria-hidden="true" tabindex="-1"></a>') + \
         (f'<a class="nx" href="../{nxt["slug"]}/" rel="next"><small>Next document</small><b>{esc(nxt["nav"])} &rarr;</b></a>' if nxt else '<a class="none" aria-hidden="true" tabindex="-1"></a>')

    alldocs = "".join(f"<li>{a}</li>" for a in legal_list(d["slug"]))
    foot_links = "".join(legal_list(d["slug"]))
    note = f'<div class="callout" role="note"><h2>Important notice</h2><p>{d["bottom_note"]}</p><p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a></p></div>'

    return f'''<!DOCTYPE html>
<html lang="en" data-root="../../">
<head>
{GTAG}

<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#F6F9F8">
<title>{title}</title>
<meta name="description" content="{d["desc"]}">
{robots}<meta property="og:type" content="article">
<meta property="og:site_name" content="GFX Trading">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{d["desc"]}">
<link rel="icon" type="image/png" href="../../Images/favicon.png">
<link rel="apple-touch-icon" href="../../Images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,300;12..96,500;12..96,700;12..96,800&family=Schibsted+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/legal.css">
</head>
<body>

<nav>
  <a class="logo" href="../../" aria-label="GFX Trading, back to the website"></a>
  <a class="navback" href="../../">&larr; GFX Trading</a>
</nav>

<header class="dhead wrap">
  <ol class="crumbs" aria-label="Breadcrumb">
    <li><a href="../../">Home</a></li>
    <li><a href="#documents">Legal &amp; Documentation</a></li>
    <li aria-current="page">{esc(d["nav"])}</li>
  </ol>
  <div class="kicker">Document {i + 1:02d} of {n:02d}</div>
  <h1>{esc(d["title"])}</h1>
  <p class="intro">{d["intro"]}</p>
  <div class="meta"><span><b>Version</b> {VERSION}</span><span><b>Last updated</b> {UPDATED}</span>{status}</div>
  {callouts}
</header>

<main class="wrap dlayout">
  <aside>
    <details class="toc" id="toc" open>
      <summary>On this page</summary>
      <ol>{"".join(toc)}</ol>
    </details>
  </aside>
  <article class="doc">
    {"".join(secs)}
  </article>
</main>

<div class="wrap dfoot">
  {note}
  <div class="pn" role="navigation" aria-label="Previous and next document">{pn}</div>
  <section class="alldocs" id="documents" aria-labelledby="alld">
    <h2 id="alld">Legal &amp; Documentation</h2>
    <ul>{alldocs}</ul>
  </section>
  <a class="home" href="../../">&larr; Return to GFX Trading</a>
</div>

<footer class="wrap">
  <div class="t">
    <a class="logo" href="../../" aria-label="GFX Trading, back to the website"></a>
    <p>A record of execution.</p>
    <div class="fl"><a href="../../#overview">Overview</a><a href="../../#plan">Plan</a><a href="../../#about">About</a><a href="../../#contact">Contact</a></div>
    <div class="fl-legal" role="group" aria-labelledby="legalHd">
      <h3 id="legalHd">Legal &amp; Documentation</h3>
      <div class="fl">{foot_links}</div>
    </div>
    {SOCIALS}
  </div>
  <p>Results shown on the website represent historical account performance and are provided for transparency. Past performance does not guarantee future results. Trading involves risk, including the potential loss of capital.</p>
  <p style="margin-top:6px">&copy; <span id="yr"></span> GFX Trading. All rights reserved.</p>
</footer>

{SCRIPT}
<script>document.getElementById('yr').textContent=new Date().getFullYear();</script>
</body>
</html>
'''


for i, d in enumerate(DOCS):
    out = os.path.join(ROOT, "legal", d["slug"])
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(i, d))
    print("wrote legal/%s/index.html" % d["slug"])
