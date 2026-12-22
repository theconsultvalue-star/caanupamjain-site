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


def load():
    posts = []
    for f in sorted((ROOT / "posts").glob("*.md")):
        _, top, body = f.read_text("utf-8").split("---\n", 2)
        p = yaml.safe_load(top)
        if p["topic"] not in [t[0] for t in S["topics"]]:
            sys.exit(f"{f.name}: topic '{p['topic']}' is not in site.yml")
        if p.get("draft") or (p["date"] > TODAY and "--all" not in sys.argv):
            continue
        p["slug"] = f.stem
        if not (ROOT / "static/images" / f"{f.stem}.png").exists():
            sys.exit(f"{f.name}: every article needs a picture. Add static/images/{f.stem}.png (1200 x 630)")
        if not p.get("image_alt"):
            sys.exit(f"{f.name}: add image_alt, one line describing the picture")
        h = markdown.markdown(body, extensions=["tables", "sane_lists"])
        p["html"] = h.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
        posts.append(p)
    return sorted(posts, key=lambda p: (p["date"], p["slug"]), reverse=True)


def page(path, title, desc, main, head="", image="tender-price-to-win"):
    up = "../" * path.count("/")
    full = S["name"] if path == "index.html" else f"{title} | {S['name']}"
    canon = URL + "/" + ("" if path == "index.html" else path)
    nav = "".join(f'<a href="{up}{h}"{" aria-current=page" if h == path else ""}>{t}</a>' for h, t in [("articles.html", "Articles"), ("about.html", "About")])
    doc = f"""<!DOCTYPE html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}/images/{image}.png"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="{e(S['name'])}" href="{URL}/feed.xml">
<link rel="stylesheet" href="{up}style.css"></head><body>
<header class="cover"><div class="in bar"><a class="name" href="{up}index.html">{e(S['name'])}</a><nav aria-label="Main">{nav}</nav></div>{head}<div class="stitch"></div></header>
<main>{main}</main>
<footer><div class="in"><p>Articles here are for education only and are not professional advice.</p><nav aria-label="Footer"><a href="{up}disclaimer.html">Disclaimer</a><a href="{up}privacy.html">Privacy</a><a href="{up}feed.xml">RSS feed</a></nav></div></footer>
</body></html>"""
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, "utf-8")


def item(p):
    return f'<li><a class="pic" href="articles/{p["slug"]}.html" tabindex="-1" aria-hidden="true"><img src="images/{p["slug"]}.png" alt="" width="1200" height="630" loading="lazy"></a><div><div class="meta">{e(p["topic"])}, {nice(p["date"])}</div><h3><a href="articles/{p["slug"]}.html">{e(p["title"])}</a></h3><p>{e(p["summary"])}</p></div></li>'


def simple(path, title, desc, md):
    page(path, title, desc, f'<div class="in body">{markdown.markdown(md)}</div>', f'<div class="in phead"><h1>{e(title)}</h1></div>')


posts = load()
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree(ROOT / "static", OUT)
(OUT / "CNAME").write_text(S["domain"] + "\n")
(OUT / ".nojekyll").write_text("")

pos = lambda v: f"{(v - 74) * 10:.1f}%"
HERO = f"""<div class="in hero"><h1>{e(S['tagline'])}</h1><p>{e(S['intro'])}</p>
<p class="cap">What should you bid on an ₹85 lakh tender? <a href="articles/tender-price-to-win.html">See how this is worked out</a></p>
<div class="price" role="img" aria-label="Example tender, in lakh rupees: break-even 74.83, minimum 77.98, suggested bid 79.05, highest past winner 81.52, target 83.25">
<div class="rule"></div><div class="room" style="left:{pos(77.98)};right:{100-(81.515-74)*10:.1f}%"></div>
{''.join(f'<i class="tick" style="left:{pos(v)}"></i>' for v in (74.83,77.98,79.05,81.52,83.25))}
<div class="m up bid" style="left:{pos(79.05)}">Suggested bid<b>₹79.05 lakh</b></div>
<div class="m up r" style="left:100%">Target<b>₹83.25</b></div>
<div class="m dn l" style="left:0">Break-even<b>₹74.83</b></div><div class="m dn" style="left:{pos(77.98)}">Minimum<b>₹77.98</b></div><div class="m dn" style="left:{pos(81.52)}">Highest past winner<b>₹81.52</b></div></div></div>"""

have = {p["topic"] for p in posts}
topics = "".join(f'<div><dt>{f"""<a href="articles.html#{slug(t)}">{e(t)}</a>""" if t in have else e(t)}</dt><dd>{e(d)}{"" if t in have else ". First article coming soon."}</dd></div>' for t, d in S["topics"])
page("index.html", S["name"], S["intro"],
     f'<section><div class="in"><h2>Latest articles</h2><ul class="list">{"".join(map(item, posts[:6]))}</ul></div></section>'
     f'<section class="topics"><div class="in"><h2>What you can learn here</h2><dl>{topics}</dl></div></section>'
     '<section><div class="in tool"><div><h2>Tender pricing sheet</h2><p>Enter your costs and past winning bids. The sheet shows your break-even price, your minimum price and a suggested bid.</p></div><a class="btn" href="tender-pricing-and-price-to-win.xlsx" download>Download Excel sheet</a></div></section>', HERO)

groups = "".join(f'<section id="{slug(t)}"><div class="in"><h2>{e(t)}</h2><ul class="list">{"".join(item(p) for p in posts if p["topic"] == t)}</ul></div></section>' for t, _ in S["topics"] if t in have)
page("articles.html", "Articles", "All articles by topic.", groups, '<div class="in phead"><h1>Articles by topic</h1></div>')

for p in posts:
    link = f"{URL}/articles/{p['slug']}.html"
    mail = f'<p><a href="mailto:{e(S["email"])}?subject={quote(p["title"])}">Send your answer by email</a></p>' if S.get("email") else ""
    dl = f'<p><a class="btn" href="../{p["download"]}" download>{e(p["download_label"])}</a></p>' if p.get("download") else ""
    page(f"articles/{p['slug']}.html", p["title"], p["summary"],
         f'<div class="lead"><img src="../images/{p["slug"]}.png" alt="{e(p["image_alt"])}" width="1200" height="630"></div><article class="in body">{p["html"]}{dl}<div class="ask"><h2>Think it over</h2><p>{e(p["question"])}</p>{mail}<p><a href="https://wa.me/?text={quote(p["title"] + " " + link)}">Discuss this on WhatsApp</a></p></div><p class="note">Examples are made up and simplified. For education only, not professional advice.</p><p><a href="../articles.html">All articles</a></p></article>',
         f'<div class="in phead"><p>{e(p["topic"])}, {nice(p["date"])}</p><h1>{e(p["title"])}</h1></div>', p["slug"])

contact = f"\n\n## Contact\n\nEmail: [{S['email']}](mailto:{S['email']})" if S.get("email") else ""
simple("about.html", "About this site", "What this site covers and how each article works.", f"""This site explains the money side of running a business in India: pricing, tenders, cash flow, tax, deals and capital spending.

Each article answers one question. It works through an example in rupees, lists common mistakes and ends with a checklist you can use.

New articles are planned for every Monday, Wednesday and Friday.{contact}""")
simple("disclaimer.html", "Disclaimer", "Terms on which the articles are offered.", """The articles, examples and spreadsheets on this site are for general education. They are not accounting, tax, legal or investment advice, and reading them does not create a professional relationship.

Laws and rates change, and every business is different. Check the current law and take advice on your own facts before you act.

Figures in examples are made up unless a source is given. Nothing here is an invitation to engage professional services.""")
simple("privacy.html", "Privacy", "What this site collects.", """This site has no login, no forms and no advertising. It does not set its own cookies.

The site is hosted by GitHub, which receives your internet address when a page loads, as with any website. GitHub's own privacy policy applies.

Please do not send PAN, Aadhaar, bank details or other private documents by email or in public discussions.""")

pages = ["", "articles.html", "about.html"] + [f"articles/{p['slug']}.html" for p in posts]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{URL}/{x}</loc></url>" for x in pages) + "</urlset>", "utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
items = "".join(f"<item><title>{e(p['title'])}</title><link>{URL}/articles/{p['slug']}.html</link><guid>{URL}/articles/{p['slug']}.html</guid><description>{e(p['summary'])}</description><pubDate>{p['date']:%a, %d %b %Y} 03:07:00 +0000</pubDate></item>" for p in posts)
(OUT / "feed.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{e(S["name"])}</title><link>{URL}</link><description>{e(S["intro"])}</description>{items}</channel></rss>', "utf-8")
print(f"Built {len(posts)} posts")
