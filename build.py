#!/usr/bin/env python3
"""Write every page of the site from content.py and drawings.py. Stdlib only.

    ./build.py      rewrites index.html, the topic pages and nav.js
"""

import html
import json
import re
from pathlib import Path

from content import AMS_IS, FAILS, PAGES, PICKS, SRC
from drawings import DRAW, small

ROOT = Path(__file__).parent
CHECKED = "23 December 2026"
HUB = "https://idvorkin-ai-tools.github.io"
FILAMENT = f"{HUB}/filament-field-map/"
SLUGS = {p["slug"] for p in PAGES} | {"index"}
LINK = re.compile(r"\[\[(.+?)\|(.+?)\]\]", re.S)


def md(text: str) -> str:
    def sub(m: re.Match[str]) -> str:
        label, key = m.groups()
        if key.startswith("@"):
            slug, _, frag = key[1:].partition("#")
            assert slug in SLUGS, key
            return f'<a href="{slug}.html{"#" + frag if frag else ""}">{label}</a>'
        if key.startswith("^"):
            return f'<a href="{FILAMENT}{key[1:]}">{label}</a>'
        return f'<a href="{html.escape(SRC[key][0])}" target="_blank" rel="noopener">{label}</a>'
    text = re.sub(r"<<(\w+)>>", lambda m: DRAW[m[1]](), text)
    return LINK.sub(sub, text)


def sources(body: str) -> str:
    """Every source the page links to, in order of first use."""
    keys = list(dict.fromkeys(k for _, k in LINK.findall(body) if k[0] not in "@^"))
    items = "".join(f'<li><a href="{html.escape(SRC[k][0])}" target="_blank" rel="noopener">{SRC[k][1]}</a></li>' for k in keys)
    return f'<details class="srcs" id="sources"><summary>Sources ({len(keys)}), checked {CHECKED}</summary><ul>{items}</ul></details>'


def page(path: str, title: str, desc: str, eyebrow: str, right: str, body: str, js: str = "") -> None:
    home = path == "index.html"
    full = "3D Printing, Explained" if home else f"{title} · 3D Printing, Explained"
    back = "" if home else '\n  <a class="back" href="index.html#pages">All pages</a>'
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{full}</title>
<meta name="description" content="{html.escape(desc)}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="paper.css" />
<link rel="stylesheet" href="print.css" />
</head>
<body>
<header class="bar"><div class="bar-in">
  <div class="brand"><span class="dot"></span>3D PRINTING</div>
  <a class="front-door" href="{HUB}/">&larr; Front Door</a>{back}
</div></header>
<main{' class="home"' if home else ''}>
  <div class="eyebrow"><span class="box wb mono">{eyebrow}</span><span class="mono">{right}</span></div>
{md(body)}
</main>
<footer>
  An independent guide to 3D printing at home on a Bambu Lab P2S. Not affiliated with Bambu Lab, and there are no affiliate links. Facts, settings and links checked {CHECKED}. Part of <a href="{HUB}/">the field maps</a>.
</footer>
<script src="nav.js" defer></script>
{'<script src="picker.js" defer></script>' + chr(10) if home else ''}{f'<script src="{js}" defer></script>' + chr(10) if js else ''}<script src="{HUB}/assets/annotate.js" defer></script>
<script src="{HUB}/assets/analytics.js" defer></script>
</body>
</html>
'''
    assert not re.search(r"\[\[|<<|\{\{", out), path
    (ROOT / path).write_text(out)


def failures() -> str:
    index = "".join(f'<a class="failcard" href="#{k}">{small(k)}<span>{name}</span></a>' for k, name, _, _ in FAILS)
    out = f'<div class="failgrid">{index}</div>\n'
    for k, name, see, fixes in FAILS:
        steps = "".join(f"<li>{f}</li>" for f in fixes)
        out += f'<section class="fail" id="{k}"><h2>{name}</h2><div class="failrow">{small(k)}<div><p>{see}</p><ol>{steps}</ol></div></div></section>\n'
    return out + '''<h2 id="none">None of these?</h2>
  <p>Change one thing at a time, and print something small to test it. Go back to the standard preset for your filament first. If one model always fails in the same place, the file itself [[may be broken|p-broken]], with holes or missing faces. Try another one.</p>'''


def picks() -> str:
    btns = "".join(f'<button type="button" data-pick="{i}" aria-controls="ans-{i}" aria-pressed="false">{label}</button>' for i, label, *_ in PICKS)
    answers = "".join(f'<div class="ans" id="ans-{i}"><p class="q">{label}</p><p class="use">[[{link}|@{slug}]]</p><p>{why}</p></div>' for i, label, slug, link, why in PICKS)
    return f'<div class="picker" id="pick-app"><div class="btns" role="group" aria-label="What do you want to do?">{btns}</div><div class="answers" aria-live="polite">{answers}</div></div>'


def home() -> None:
    cards = "".join(f'<a class="fcard plain" href="{p["slug"]}.html"><span class="tx"><b>{p["title"]}</b><span class="d">{p["card"]}</span></span></a>' for p in PAGES)
    page("index.html", "", "How to 3D print at home on a Bambu Lab P2S, in plain words: from a file to a finished print, and what to do when it goes wrong.",
         "3D PRINTING", "for the Bambu Lab P2S", f'''  <h1>3D printing, explained</h1>
  <p class="lead">How to get from an idea to a good print on a Bambu Lab P2S, and what to do when it goes wrong.</p>
  <section id="picker"><h2>What do you want to do?</h2>
  {picks()}
  <p class="note">You’ll see “AMS” a lot. It stands for Automatic Material System: {AMS_IS}. [[More words|@the-printer#words]]</p></section>
  <section id="three"><h2>If you only remember three things</h2>
  <ol><li><b>Wash the plate</b> with dish soap when prints stop sticking.</li><li><b>Drag through the preview</b> from bottom to top before you press Print.</li><li><b>Turn the model</b> before you change any setting.</li></ol></section>
  <section id="pages"><h2>All pages</h2><div class="fcards">{cards}</div></section>
  <section id="sister"><h2>Which plastic?</h2><div class="fcards"><a class="fcard plain" href="{FILAMENT}"><span class="tx"><b>3D printing filaments, explained</b><span class="d">The sister site. What each spool is for, how to set it up, and which to leave for later.</span></span></a></div></section>''')


def nav() -> None:
    groups = [["Start here", [["index.html", "Home · what do you want to do?"]]], ["The pages", [[f'{p["slug"]}.html', p["title"]] for p in PAGES]]]
    f = ROOT / "nav.js"
    s, n = re.subn(r"^  var PAGES = .*;$", lambda _: f"  var PAGES = {json.dumps(groups, ensure_ascii=False)};", f.read_text(), flags=re.M)
    assert n == 1
    f.write_text(s)


def main() -> None:
    for i, p in enumerate(PAGES):
        nxt = PAGES[(i + 1) % len(PAGES)]
        body = p["body"] or failures()
        whole = f'''  <h1>{p["title"]}</h1>
  <p class="one" id="one">{p["one"]}</p>
{body}
  {sources(body)}
  <p class="nextup">Next: [[{nxt["title"]}|@{nxt["slug"]}]] · [[What do you want to do?|@index#picker]]</p>'''
        page(f'{p["slug"]}.html', p["title"], p["one"], p["eye"], f"{i + 1} of {len(PAGES)}", whole, p.get("js", ""))
        if "checked" in p:
            f = ROOT / f'{p["slug"]}.html'
            f.write_text(f.read_text().replace(CHECKED, p["checked"]))
    home()
    nav()
    print(f"wrote {len(PAGES) + 1} pages")


if __name__ == "__main__":
    main()
