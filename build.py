"""Builds the website into _site. Posts dated in the future stay hidden until their day (India time)."""
import datetime as dt, html, pathlib, re, shutil, sys
from urllib.parse import quote
import markdown, yaml

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "_site"
S = yaml.safe_load((ROOT / "site.yml").read_text("utf-8"))
URL = "https://" + S["domain"]
TODAY = dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).date()
e = lambda s: html.escape(str(s), quote=True)
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
nice = lambda d: f"{d.day} {d:%B %Y}"


import hashlib
CSSV = hashlib.md5(open("static/style.css", "rb").read()).hexdigest()[:8]  # new link when the design changes

def load():
    posts = []
    for f in sorted((ROOT / "posts").glob("*.md")):
        _, top, body = f.read_text("utf-8").split("---\n", 2)
        p = yaml.safe_load(top)
        if p["topic"] not in [t[0] for t in S["topics"]]:
            sys.exit(f"{f.name}: topic '{p['topic']}' is not in site.yml")
        if (p.get("draft") and "--drafts" not in sys.argv) or (p["date"] > TODAY and "--all" not in sys.argv):
            continue
        p["slug"] = f.stem
        if not (ROOT / "static/images" / f"{f.stem}.jpg").exists():
            sys.exit(f"{f.name}: every blog needs a picture. Add static/images/{f.stem}.jpg (1200 x 630)")
        if not p.get("image_alt"):
            sys.exit(f"{f.name}: add image_alt, one line describing the picture")
        h = markdown.markdown(body, extensions=["tables", "sane_lists", "md_in_html", "toc"])
        p["html"] = h.replace("₹ lakh", "₹&nbsp;lakh").replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
        posts.append(p)
    return sorted(posts, key=lambda p: (p["date"], p["slug"]), reverse=True)


NAV = [("blogs.html", "Blogs"), ("blogs.html#news-and-views", "News"), ("index.html#topics", "Topics"), ("about.html", "About")]


def page(path, title, desc, main, image="hero"):
    up = "../" * path.count("/")
    full = f"{S['name']} | Business, tax and finance blogs" if path == "index.html" else f"{title} | {S['name']}"
    canon = URL + "/" + ("" if path == "index.html" else path)
    here = "blogs.html" if path.startswith("blogs") else path
    nav = "".join(f'<a href="{up}{h}"{" aria-current=page" if h == here else ""}>{t}</a>' for h, t in NAV if t != "News" or "News and views" in have)
    doc = f"""<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}/images/{image}.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="{e(S['name'])}" href="{URL}/feed.xml">
<link rel="preload" href="{up}fonts/anek-latin-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}fonts/mukta-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{up}style.css?v={CSSV}"></head><body>
<header><div class="in bar"><a class="name" href="{up}index.html"><img src="{up}favicon.svg" alt="" width="44" height="44"><span>{e(S['name'])}<small>{e(S['domain'])}</small></span></a><nav aria-label="Main">{nav}</nav><a class="btn" href="{up}blogs.html">Read the blogs</a></div></header>
<main>{main}</main>
<footer><div class="in"><div><strong>{e(S['name'])}</strong><p>Blogs and tools here are for education only and are not professional advice.</p></div><nav aria-label="Footer"><a href="{up}blogs.html">Blogs</a><a href="{up}about.html">About</a><a href="{up}disclaimer.html">Disclaimer</a><a href="{up}privacy.html">Privacy</a><a href="{up}feed.xml">RSS feed</a></nav></div></footer>
</body></html>"""
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, "utf-8")


def card(p, up=""):
    return f'<article class="post" data-topic="{slug(p["topic"])}"><a href="{up}blogs/{p["slug"]}.html"><div class="im"><img src="{up}images/{p["slug"]}.jpg" alt="{e(p["image_alt"])}" width="1200" height="630" loading="lazy"></div><div class="meta">{e(p["topic"])}, {nice(p["date"])}</div><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p></a></article>'


def simple(path, title, desc, md):
    page(path, title, desc, f'<div class="phead"><div class="in"><h1>{e(title)}</h1></div></div><div class="in"><div class="body" style="margin:0">{markdown.markdown(md)}</div></div>')


posts = load()
have = {p["topic"] for p in posts}
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(ROOT / "static", OUT)
(OUT / "CNAME").write_text(S["domain"] + "\n")
(OUT / ".nojekyll").write_text("")

pos = lambda v: f"{(v - 74) * 10:.1f}%"
PRICE = f"""<div class="calc"><p>Example: what to bid on an ₹85 lakh tender</p>
<div class="price" role="img" aria-label="In lakh rupees: break-even 74.83, minimum 77.98, suggested bid 79.05, highest past winner 81.52, target 83.25">
<div class="rule"></div><div class="room" style="left:{pos(77.98)};right:{100-(81.515-74)*10:.1f}%"></div>
{''.join(f'<i class="tick{" g" if v == 79.05 else ""}" style="left:{pos(v)}"></i>' for v in (74.83,77.98,79.05,81.52,83.25))}
<div class="m up bid" style="left:{pos(79.05)}">Suggested bid<b>₹79.05 lakh</b></div><div class="m up r" style="left:100%">Target<b>₹83.25</b></div>
<div class="m dn l" style="left:0">Break-even<b>₹74.83</b></div><div class="m dn" style="left:{pos(77.98)}">Minimum<b>₹77.98</b></div><div class="m dn" style="left:{pos(81.52)}">Highest past winner<b>₹81.52</b></div></div></div>"""

have = {p["topic"] for p in posts}
topics = "".join(f'<li><h3>{f"""<a href="blogs.html#{slug(t)}">{e(t)}</a>""" if t in have else e(t)}</h3><p>{e(d)}</p></li>' for t, d in S["topics"]) + '<li><h3><a href="#tool">Free tools</a></h3><p>Excel sheets and checklists you can use today</p></li>'
page("index.html", S["name"], S["intro"],
     f'<div class="hero"><div class="in"><div class="txt"><h1>{e(S["tagline"])}</h1><p>{e(S["intro"])}</p><div class="acts"><a class="btn" href="blogs.html">Read the blogs</a><a class="btn line" href="#tool">Get the free tender sheet</a></div></div><img src="images/hero.jpg" alt="Blue glass towers rising from left to right like a growth chart" width="1400" height="1100"></div></div>'
     f'<section><div class="in"><div class="top"><h2>Latest blogs</h2><a href="blogs.html">See all blogs</a></div><div class="grid lead">{"".join(map(card, posts[:5]))}</div></div></section>'
     f'<section class="topics" id="topics"><div class="in"><h2>What you can learn here</h2><ul>{topics}</ul></div></section>'
     f'<section class="tool" id="tool"><div class="in"><div><h2>Price your next tender with a free Excel sheet</h2><p>Enter your costs and past winning bids. The sheet shows your break-even price, your minimum price and a suggested bid.</p>' + ('<p>New: <a href="blogs/new-year-money-plan-2027.html">get the free 2027 money planner</a>.</p>' if any(p["slug"] == "new-year-money-plan-2027" for p in posts) else "") + '<div class="acts"><a class="btn" href="tender-pricing-and-price-to-win.xlsx" download>Download Excel sheet</a>'
     + (f'<a class="btn line" href="blogs/tender-price-to-win.html">See how it works</a>' if any(p["slug"] == "tender-price-to-win" for p in posts) else "") + f'</div></div>{PRICE}</div></section>'
     '<section class="how"><div class="in"><h2>Every blog helps you make one decision</h2><dl><div><dt>One question</dt><dd>Such as whether to buy a machine or bid for a tender.</dd></div><div><dt>A rupee example</dt><dd>The full working, so you can swap in your own numbers.</dd></div><div><dt>Common mistakes</dt><dd>What usually goes wrong, and what it costs.</dd></div><div><dt>A checklist</dt><dd>Steps you can use the same day.</dd></div></dl></div></section>')

used = [t for t, _ in S["topics"] if t in have]
buttons = '<button type="button" data-t="" aria-pressed="true">All</button>' + "".join(f'<button type="button" data-t="{slug(t)}" aria-pressed="false">{e(t)}</button>' for t in used)
page("blogs.html", "Blogs", "All blogs on starting, running and growing a business.",
     f'<div class="phead"><div class="in"><h1>Blogs</h1><p>New blogs every Monday, Wednesday and Friday.</p></div></div><section style="padding-top:44px"><div class="in"><div class="filter" role="group" aria-label="Filter by topic">{buttons}</div><div class="grid">{"".join(map(card, posts))}</div></div></section>'
     """<script>
const bs=[...document.querySelectorAll('.filter button')],show=t=>{if(!bs.some(b=>b.dataset.t===t))t='';bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t));document.querySelectorAll('.post').forEach(p=>p.hidden=!!t&&p.dataset.topic!==t)};
bs.forEach(b=>b.onclick=()=>show(b.dataset.t));const go=()=>show(location.hash.slice(1));addEventListener('hashchange',go);go();
</script>""")

for p in posts:
    link = f"{URL}/blogs/{p['slug']}.html"
    mail = f'<p><a href="mailto:{e(S["email"])}?subject={quote(p["title"])}">Send your answer by email</a></p>' if S.get("email") else ""
    dl = f'<p><a class="btn" href="../{p["download"]}" download>{e(p["download_label"])}</a></p>' if p.get("download") else ""
    if p.get("downloads"):
        box = '<div class="free"><h2>Free with this blog</h2><div class="acts">' + "".join(f'<a class="btn{" line" if i else ""}" href="../{f}" download>{e(t)}</a>' for i, (f, t) in enumerate(p["downloads"])) + "</div></div>"
        p["html"] = p["html"].replace("<p>[[downloads]]</p>", box)
        dl = box
    src = '<p class="src">Facts checked from: ' + ", ".join(f'<a href="{e(u)}" title="{e(t)}">{e(n)}</a>' for n, u, t in p["sources"]) + "</p>" if p.get("sources") else ""
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["html"])
    toc = '<details class="toc"><summary>What is in this blog</summary><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads) + "</ol></details>" if len(heads) > 4 else ""
    mins = max(2, round(len(re.sub(r"<[^>]+>", " ", p["html"]).split()) / 180))
    others = [q for q in posts if q is not p][:3]
    more = f'<section class="more"><div class="in"><div class="top"><h2>More blogs</h2><a href="../blogs.html">See all blogs</a></div><div class="grid">{"".join(card(q, "../") for q in others)}</div></div></section>' if others else ""
    page(f"blogs/{p['slug']}.html", p["title"], p["summary"],
         f'<div class="ahead"><div class="in"><p>{e(p["topic"])}, {nice(p["date"])}, {mins} minute read</p><h1>{e(p["title"])}</h1><p class="lede">{e(p["summary"])}</p></div></div><div style="background:linear-gradient(var(--sky) 60%,var(--paper) 60%)"><div class="leadimg" style="background:none"><img src="../images/{p["slug"]}.jpg" alt="{e(p["image_alt"])}" width="1200" height="630"></div></div>'
         f'<article class="in body">{toc}{p["html"]}{dl}<div class="ask"><h2>Think it over</h2><p>{e(p["question"])}</p>{mail}<p><a href="https://wa.me/?text={quote(p["title"] + " " + link)}">Discuss this on WhatsApp</a></p></div><p class="note">Examples are made up and simplified. Views are personal. For education only, not professional advice.</p>{src}</article>{more}', p["slug"])

contact = f"\n\n## Contact\n\nEmail: [{S['email']}](mailto:{S['email']})" if S.get("email") else ""
simple("about.html", "About this site", "What this site covers and how each blog works.", f"""This site explains money in plain words for people who earn a salary or run a business in India. It covers tax, savings, loans, pricing, tenders, cash flow, deals and capital spending.

Each blog answers one question. It works through an example in rupees, lists common mistakes and ends with a checklist you can use.

New blogs are planned for every Monday, Wednesday and Friday.{contact}""")
simple("disclaimer.html", "Disclaimer", "Terms on which the blogs are offered.", """The blogs, examples and spreadsheets on this site are for general education. They are not accounting, tax, legal or investment advice, and reading them does not create a professional relationship.

Laws and rates change, and every business is different. Check the current law and take advice on your own facts before you act.

Figures in examples are made up unless a source is given. Nothing here is an invitation to engage professional services.""")
simple("privacy.html", "Privacy", "What this site collects.", """This site has no login, no forms and no advertising. It does not set its own cookies.

The site is hosted by GitHub, which receives your internet address when a page loads, as with any website. GitHub's own privacy policy applies.

Please do not send PAN, Aadhaar, bank details or other private documents by email or in public discussions.""")

pages = ["", "blogs.html", "about.html"] + [f"blogs/{p['slug']}.html" for p in posts]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}/{x}</loc></url>" for x in pages) + "</urlset>", "utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
items = "".join(f"<item><title>{e(p['title'])}</title><link>{URL}/blogs/{p['slug']}.html</link><guid>{URL}/blogs/{p['slug']}.html</guid><description>{e(p['summary'])}</description><pubDate>{p['date']:%a, %d %b %Y} 03:07:00 +0000</pubDate></item>" for p in posts)
(OUT / "feed.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{e(S["name"])}</title><link>{URL}</link><description>{e(S["intro"])}</description>{items}</channel></rss>', "utf-8")
print(f"Built {len(posts)} posts")
