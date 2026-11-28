#!/usr/bin/env python3
"""Build the Everyday Future site into dist/.

Usage:
  python3 build.py                  # build for Cloudflare Pages (clean URLs)
  python3 build.py --explicit-index # links end in index.html (for opening files locally)
"""
import html, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
STATIC = ROOT / "static"
DIST = ROOT / "dist"
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif"}
EXPLICIT = "--explicit-index" in sys.argv

try:
    from PIL import Image, ImageOps
except ImportError:
    Image = None

SITE = json.loads((CONTENT / "site.json").read_text(encoding="utf-8"))
E = html.escape


# ---------------------------------------------------------------- content parsing
LIST_KEYS = {"meta", "link", "caption", "focus"}

def read_doc(path):
    text = path.read_text(encoding="utf-8")
    fm, body = {}, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
                continue
            k, v = line.split(":", 1)
            k, v = k.strip().lower(), v.strip()
            if k in LIST_KEYS:
                fm.setdefault(k, []).append([s.strip() for s in v.split("|", 1)])
            else:
                fm[k] = v
    return fm, body.strip()

def inline(s):
    s = E(s, quote=False)
    def link(m):
        label, href = m.group(1), m.group(2)
        ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
        return f'<a href="{href}"{ext}>{label}</a>'
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", s)
    return s

def markdown(text):
    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l.rstrip() for l in block.strip().splitlines()]
        if not lines:
            continue
        if lines[0].startswith("## "):
            out.append(f"<h2 class=\"sub\">{inline(lines[0][3:])}</h2>")
            lines = lines[1:]
            if not lines:
                continue
        if all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)

SECTIONS = SITE.get("sections") or [{"id": "work", "dir": "", "title": "Selected work", "label": "Work", "grid": 9}]

def load_projects(section):
    """Projects in one section folder (content/projects/<dir>/), in folder-name order."""
    base = CONTENT / "projects" / section.get("dir", "")
    projects = []
    if not base.exists():
        return projects
    for folder in sorted(p for p in base.iterdir() if p.is_dir()):
        doc = folder / "project.md"
        if not doc.exists():
            continue
        fm, body = read_doc(doc)
        if fm.get("draft", "").lower() in ("true", "yes"):
            continue
        slug = fm.get("slug") or re.sub(r"^\d+[-_]", "", folder.name)
        imgs = sorted(p for p in (folder / "images").glob("*") if p.suffix.lower() in IMG_EXT) if (folder / "images").exists() else []
        by_name = {p.name: p for p in imgs}
        hero = by_name.get(fm.get("hero", "")) or (imgs[0] if imgs else None)
        cover = by_name.get(fm.get("cover", "")) or hero
        captions = {pair[0]: pair[1] for pair in fm.get("caption", []) if len(pair) == 2}
        focus = {pair[0]: pair[1] for pair in fm.get("focus", []) if len(pair) == 2}
        projects.append(dict(
            folder=folder, slug=slug, fm=fm, body=body,
            title=fm.get("title", slug), teaser=fm.get("teaser", ""),
            tags=[t.strip() for t in fm.get("tags", "").split(",") if t.strip()],
            images=imgs, hero=hero, cover=cover,
            gallery=[p for p in imgs if p != hero], captions=captions, focus=focus,
            section=section,
        ))
    for i, p in enumerate(projects):
        p["num"] = f"{i + 1:02d}"
    return projects


# ---------------------------------------------------------------- images
def header_size(path):
    """Width and height read from the file header (used when Pillow isn't installed)."""
    try:
        d = path.read_bytes()
        if d[:8] == b"\x89PNG\r\n\x1a\n":
            return int.from_bytes(d[16:20], "big"), int.from_bytes(d[20:24], "big")
        if d[:6] in (b"GIF87a", b"GIF89a"):
            return int.from_bytes(d[6:8], "little"), int.from_bytes(d[8:10], "little")
        if d[:4] == b"RIFF" and d[8:12] == b"WEBP":
            kind = d[12:16]
            if kind == b"VP8X":
                return 1 + int.from_bytes(d[24:27], "little"), 1 + int.from_bytes(d[27:30], "little")
            if kind == b"VP8 ":
                return int.from_bytes(d[26:28], "little") & 0x3FFF, int.from_bytes(d[28:30], "little") & 0x3FFF
            if kind == b"VP8L":
                b = d[21:25]
                return 1 + (((b[1] & 0x3F) << 8) | b[0]), 1 + (((b[3] & 0xF) << 10) | (b[2] << 2) | ((b[1] & 0xC0) >> 6))
        if d[:2] == b"\xff\xd8":
            i = 2
            while i < len(d) - 9:
                if d[i] != 0xFF:
                    i += 1
                    continue
                marker = d[i + 1]
                if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                    return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
                i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    except Exception:
        pass
    return 3, 2

def put_image(src, dest, max_px):
    """Copy (and resize, if Pillow is available) one image. Returns (file name, (width, height))."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if Image is None or src.suffix.lower() in (".gif", ".avif"):
        shutil.copy2(src, dest)
        return dest.name, header_size(src)
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im)
        im.thumbnail((max_px, max_px))
        size = im.size
        if src.suffix.lower() == ".png" and im.mode in ("RGBA", "LA", "P"):
            dest = dest.with_suffix(".png")
            im.save(dest, optimize=True)
        else:
            dest = dest.with_suffix(".jpg")
            im.convert("RGB").save(dest, quality=82, optimize=True, progressive=True)
    return dest.name, size

def publish_images(p):
    out = DIST / "work" / p["slug"] / "images"
    p["full"], p["thumb"], p["ratio"] = {}, {}, {}
    for src in p["images"]:
        name, (w, h) = put_image(src, out / src.name, 2400)
        p["full"][src] = name
        p["ratio"][src] = w / h if h else 1.5
        p["thumb"][src] = "thumbs/" + put_image(src, out / "thumbs" / src.name, 1200)[0]

def clamp(x, lo, hi):
    return max(lo, min(hi, x))

def focus_style(p, src):
    """Optional 'focus: 01.jpg | top' in project.md sets which part of an image stays in a crop."""
    f = p["focus"].get(src.name) if src is not None else None
    return f' style="object-position: {E(f)}"' if f else ""


# ---------------------------------------------------------------- page parts
def href_page(root, path=""):
    """Link to a directory page: '' for home, 'work/slug/' etc."""
    if EXPLICIT:
        return f"{root}{path}index.html"
    return f"{root}{path}" if (root or path) else "./"

def placeholder(label, cls=""):
    return f'<div class="ph {cls}"><span>[{E(label)}]</span></div>'

def header(root, active=None):
    """
    Render the shared header with Work, About, and Contact navigation.

    :param root: URL prefix from the current page to the site root.
    :param active: Key of the current navigation item, if any.
    :returns: Header HTML.
    """
    home = href_page(root)
    def a(label, url, key, extra=""):
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{url}"{cur}{extra}>{label}</a>'
    contact_link = a("Contact →", "#contact", "contact", ' class="accent"')
    return f'''<header class="site-header">
<div class="wrap bar">
<a class="brand" href="{home}">
<img src="{root}static/img/logo.svg" alt="" width="26" height="28">
<span class="name">{E(SITE["name"])}</span>
<span class="descriptor">{E(SITE.get("descriptor", ""))}</span>
</a>
<nav class="nav" aria-label="Main">
{a("Work", home, "home")}
{a("About", href_page(root, "about/"), "about")}
{contact_link}
</nav>
</div>
</header>'''

def ribbon(root):
    """
    Render the client logo strip with lazy-loaded images.

    :param root: URL prefix from the current page to the site root.
    :returns: Logo strip HTML, or an empty string if no clients are configured.
    """
    clients = SITE.get("clients", [])
    if not clients:
        return ""
    logos = "".join(f'<img src="{root}static/img/clients/{E(c["file"])}" alt="{E(c["name"])}" loading="lazy" style="height:{int(c.get("height", 34))}px">' for c in clients)
    return f'''<section class="ribbon" aria-label="Clients">
<div class="wrap ribbon-inner">
<span class="label">{E(SITE.get("clients_label", "BUILT FOR"))}</span>
<div class="logos">{logos}</div>
</div>
</section>'''

def contact(title=None):
    c = SITE["contact"]
    opts = "".join(f"<option>{E(o)}</option>" for o in c.get("project_types", []))
    action = c.get("form_action", "").strip()
    form_attrs = f'action="{E(action)}" method="POST"' if action else f'data-mailto="{E(c["email"])}"'
    return f'''<section id="contact" class="contact">
<div class="wrap contact-inner">
<div class="contact-copy">
<div class="kicker">// CONTACT</div>
<h2>{E(title or c["title"])}</h2>
<p class="muted">{E(c.get("text", ""))}</p>
<p class="mono email"><a href="mailto:{E(c["email"])}">{E(c["email"])}</a></p>
</div>
<form class="contact-form" {form_attrs}>
<label>NAME<input type="text" name="name" autocomplete="name" required></label>
<label>EMAIL<input type="email" name="email" autocomplete="email" required></label>
<label class="span">PROJECT TYPE<select name="project_type">{opts}</select></label>
<label class="span">WHAT ARE YOU BUILDING?<textarea name="message" rows="5" required></textarea></label>
<input type="hidden" name="_subject" value="{E(c.get("subject", "New inquiry from the website"))}">
<input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="span form-foot"><button type="submit" class="btn">Send message</button><span class="form-status" role="status"></span></div>
</form>
</div>
</section>'''

def footer():
    links = "".join(f'<a href="{E(l["url"])}">{E(l["label"])}</a>' for l in SITE.get("footer_links", []))
    return f'''<footer class="site-footer">
<div class="wrap bar">
<span>© {SITE.get("year", "2026")} {E(SITE.get("legal_name", SITE["name"]))}</span>
<span class="links">{links}</span>
</div>
</footer>'''

LIGHTBOX = '''<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer" hidden>
<div class="lb-stage"><img class="lb-img" alt=""></div>
<button type="button" class="lb-btn lb-close" aria-label="Close">✕</button>
<button type="button" class="lb-btn lb-prev" aria-label="Previous image">←</button>
<button type="button" class="lb-btn lb-next" aria-label="Next image">→</button>
<div class="lb-bar"><span class="lb-caption"></span><span class="lb-count mono"></span></div>
</div>'''

def page(root, title, description, body, active=None, lightbox=False, canonical=""):
    accent = SITE.get("accent", "#3BB4D8")
    full_title = f"{title} — {SITE['name']}" if title else f"{SITE['name']} {SITE.get('descriptor', '').title()}".strip()
    base = SITE.get("base_url", "").rstrip("/")
    canon = f'<link rel="canonical" href="{E(base + "/" + canonical)}">\n<meta property="og:url" content="{E(base + "/" + canonical)}">' if base else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(description)}">
<meta property="og:title" content="{E(full_title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:type" content="website">
{canon}
<link rel="icon" href="{root}static/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}static/css/site.css">
<style>:root{{--accent:{E(accent)}}}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(root, active)}
{body}
{footer()}
{LIGHTBOX if lightbox else ""}
<script src="{root}static/js/site.js" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- pages
def card(p, root):
    url = href_page(root, f"work/{p['slug']}/")
    if p["cover"]:
        img = f'<div class="frame r32"><img src="{root}work/{p["slug"]}/images/{p["thumb"][p["cover"]]}" alt="" loading="lazy"{focus_style(p, p["cover"])}></div>'
    else:
        img = placeholder(f"cover — add {p['folder'].name}/images/01.jpg", "r32")
    tags = " · ".join(t.upper() for t in p["tags"])
    return f'''<a class="card" href="{url}">
{img}
<span class="tags">{E(tags)}</span>
<span class="title">{E(p["title"])}</span>
<span class="teaser">{E(p["teaser"])}</span>
</a>'''

def work_section(sec, projects, root, first):
    """One block of work on the home page: the first `grid` projects, then a toggle for the rest."""
    n_grid = int(sec.get("grid", 9))
    shown, more = projects[:n_grid], projects[n_grid:]
    noun = sec.get("noun", "projects")
    extra = ""
    if more:
        extra = f'''<details class="more">
<summary><span class="when-closed">+ {len(more)} more {E(noun)}</span><span class="when-open">− Show fewer</span></summary>
<div class="work-grid more-grid">
{chr(10).join(card(p, root) for p in more)}
</div>
</details>'''
    intro = f'<p class="section-intro">{E(sec["intro"])}</p>' if sec.get("intro") else ""
    cls = "work-band" if first else "work-band next-section"
    return f'''<section id="{E(sec["id"])}" class="{cls}"><div class="wrap work">
<div class="section-head"><h2>{E(sec["title"])}</h2><span class="mono muted">{len(projects):02d} projects</span></div>
{intro}
<div class="work-grid">
{chr(10).join(card(p, root) for p in shown)}
</div>
{extra}
</div></section>'''

def build_home(sections):
    root = ""
    caps = "".join(f'<div class="cap"><div class="label">{i + 1:02d} / {E(c["title"].upper())}</div><div class="text">{E(c["text"])}</div></div>' for i, c in enumerate(SITE.get("capabilities", [])))
    btn = f'<div class="hero-actions"><a class="btn" href="#contact">{E(SITE["hero_button"])}</a></div>' if SITE.get("hero_button") else ""
    work = "\n".join(work_section(sec, projs, root, i == 0) for i, (sec, projs) in enumerate(sections) if projs)
    body = f'''<main id="main">
<section class="wrap hero">
<div class="kicker">{E(SITE.get("hero_label", ""))}</div>
<h1>{E(SITE["hero_title"])}</h1>
<p class="lead">{E(SITE.get("hero_text", ""))}</p>
{btn}
</section>
<section id="capabilities" class="caps" aria-label="Capabilities"><div class="wrap caps-grid">{caps}</div></section>
{work}
{ribbon(root)}
{contact()}
</main>'''
    (DIST / "index.html").write_text(page(root, "", SITE.get("description", ""), body, canonical=""), encoding="utf-8")

MOSAIC_W, MOSAIC_GAP = 1120.0, 12.0   # design width of the gallery and the gap between tiles (match site.css)

def mosaic_rows(units, target, tall_rows_ok=0.35):
    """Split units into rows whose height comes as close as possible to `target` px.

    Each row is laid out so every unit in it has the same height and keeps its proportions,
    so a row's height is (width - gaps) / (sum of the units' width/height ratios).
    Rows taller than the target cost less than rows that are too short, which leaves room
    for an occasional big feature row. Units marked wide always get a row of their own.
    """
    n = len(units)
    best = [0.0] + [float("inf")] * n
    cut = [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(max(0, j - 6), j):
            row = units[i:j]
            if len(row) > 1 and any(u["force_wide"] for u in row):
                continue
            h = (MOSAIC_W - MOSAIC_GAP * (len(row) - 1)) / sum(u["ratio"] for u in row)
            cost = (target - h) ** 2 if h < target else ((h - target) * tall_rows_ok) ** 2
            if len(row) == 1 and row[0]["ratio"] < 1.2 and n > 1:
                cost += 1e6  # a lone portrait would be enormous; only as a last resort
            if best[i] + cost < best[j]:
                best[j], cut[j] = best[i] + cost, i
    rows, j = [], n
    while j > 0:
        rows.append(units[cut[j]:j])
        j = cut[j]
    return rows[::-1]

def gallery(p):
    """
    Lay out gallery images as a mosaic shaped by each image's proportions.

    - Images are packed into rows. Columns are sized by each image's width/height ratio so every
      row has one height and images show nearly uncropped.
    - Larger galleries (8+ images) use shorter rows and occasionally stack two landscape images
      on top of each other inside a row, which gives the mosaic its nested look.
    - Files named *-wide or *-full always get a row of their own.
    - 'gallery: grid' (equal 4:3 tiles) and 'gallery: stack' (one per row, uncropped) are still available.

    :param p: Project data, including the hero and remaining images.
    :returns: Gallery HTML, or an empty string if the hero is the only image.
    """
    if p["hero"] and not p["gallery"]:
        return ""
    mode = p["fm"].get("gallery", "auto").lower()
    idx_offset = 1 if p["hero"] else 0
    items = []
    for src in p["gallery"]:
        wide = "-full" in src.stem.lower() or "-wide" in src.stem.lower()
        items.append(dict(src=src, ratio=clamp(p["ratio"][src], 0.5, 3.0), force_wide=wide))
    if not items:
        items = [dict(src=None, n=n, ratio=1.5, force_wide=False) for n in (2, 3, 4)]

    counter = [idx_offset]
    def tile(it, ar=None, grow=None):
        style = f"--ar:{ar:.3f}" if ar else f"flex-grow:{grow:.3f}"
        if it["src"] is None:
            return f'<div class="g-item ph" style="{style}"><span>[gallery — add {E(p["folder"].name)}/images/0{it["n"]}.jpg]</span></div>'
        src = it["src"]
        cap = p["captions"].get(src.name, "")
        idx = counter[0]; counter[0] += 1   # numbered in page order, so the full-screen viewer follows the page
        return (f'<a class="g-item" style="{style}" href="images/{p["full"][src]}" data-lightbox data-index="{idx}" data-caption="{E(cap)}">'
                f'<img src="images/{p["thumb"][src]}" alt="{E(cap or p["title"])}" loading="lazy"{focus_style(p, src)}></a>')

    if mode in ("grid", "stack"):
        if mode == "grid":
            cells = "".join(f"<div>{tile(it, 4 / 3)}</div>" for it in items)
        else:
            cells = "".join(f"<div>{tile(it, it['ratio'])}</div>" for it in items)
        return f'<section class="gallery {mode}" aria-label="Gallery">{cells}</section>'

    big = len(items) >= 8
    target = 280 if big else 400        # big galleries: shorter, denser rows
    # Build units: single images, or (in big galleries) two landscape images stacked vertically.
    units, i, k = [], 0, 0
    while i < len(items):
        a = items[i]
        b = items[i + 1] if i + 1 < len(items) else None
        landscape = lambda it: it["ratio"] >= 1.2 and not it["force_wide"]
        if big and b and landscape(a) and landscape(b) and k % 4 == 2:
            r = 1 / (1 / a["ratio"] + 1 / b["ratio"])
            units.append(dict(stack=[a, b], ratio=r, force_wide=False))
            i += 2
        else:
            units.append(dict(stack=None, item=a, ratio=a["ratio"], force_wide=a["force_wide"]))
            i += 1
        k += 1

    def render_unit(u, ar):
        if u["stack"]:
            inner = "".join(tile(it, grow=1 / it["ratio"]) for it in u["stack"])
            return f'<div class="g-stack" style="--ar:{ar:.3f}">{inner}</div>'
        return tile(u["item"], ar)

    html_rows = []
    for row in mosaic_rows(units, target, 1.0 if big else 0.35):
        if len(row) == 1:
            u = row[0]
            if u["ratio"] < 1.2:
                html_rows.append(f'<div class="g-row solo-tall">{render_unit(u, u["ratio"])}</div>')
            else:
                ar = clamp(u["ratio"], 1.5, 3.0)
                html_rows.append(f'<div class="g-row">{render_unit(u, ar)}</div>')
        else:
            cols = " ".join(f"minmax(0, {u['ratio']:.3f}fr)" for u in row)
            dense = " dense" if len(row) >= 3 or any(u["stack"] for u in row) else ""
            if dense and sum(len(u["stack"]) if u["stack"] else 1 for u in row) % 2:
                dense += " odd"   # on phones the last tile of an odd row spans the full width
            tiles = "".join(render_unit(u, u["ratio"]) for u in row)
            html_rows.append(f'<div class="g-row n{len(row)}{dense}" style="grid-template-columns: {cols}">{tiles}</div>')
    cls = "gallery auto mosaic" if big else "gallery auto"
    return f'<section class="{cls}" aria-label="Gallery">{"".join(html_rows)}</section>'

def build_project(projects, i):
    """
    Write a project page with navigation within its section.

    :param projects: Ordered projects in the current section.
    :param i: Index of the project to render.
    """
    p = projects[i]
    sec = p["section"]
    root = "../../"
    prev, nxt = projects[i - 1], projects[(i + 1) % len(projects)]
    home = href_page(root)
    if p["hero"]:
        h = p["hero"]
        cap = p["captions"].get(h.name, "")
        ar = clamp(p["ratio"][h], 16 / 9, 21 / 9)
        hero = (f'<a class="proj-hero frame" style="--ar:{ar:.3f}" href="images/{p["full"][h]}" data-lightbox data-index="0" data-caption="{E(cap)}">'
                f'<img src="images/{p["thumb"][h]}" alt="{E(cap or p["title"])}"{focus_style(p, h)}></a>')
    else:
        hero = placeholder(f"hero — add {p['folder'].name}/images/01.jpg", "proj-hero r219")
    meta = "".join(f'<div class="meta-item"><div class="label">{E(pair[0].upper())}</div><div class="value">{inline((pair + [""])[1])}</div></div>' for pair in p["fm"].get("meta", []))
    links = ""
    if p["fm"].get("link"):
        rows = ""
        for pair in p["fm"]["link"]:
            label, url = (pair + ["#"])[:2]
            ext = url.startswith("http")
            if EXPLICIT and not ext and url.endswith("/"):
                url += "index.html"
            attrs = ' target="_blank" rel="noopener"' if ext else ""
            arrow = "↗" if ext else "→"
            rows += f'<a href="{E(url)}"{attrs}><span>{E(label)}</span><span aria-hidden="true">{arrow}</span></a>'
        links = f'<div class="meta-item"><div class="label">LINKS</div><div class="link-list">{rows}</div></div>'
    def pn(q, label, right):
        thumb = f'<div class="frame r43"><img src="{root}work/{q["slug"]}/images/{q["thumb"][q["cover"]]}" alt="" loading="lazy"{focus_style(q, q["cover"])}></div>' if q["cover"] else placeholder("cover", "r43")
        cls = "pn-item right" if right else "pn-item"
        url = href_page(root, "work/" + q["slug"] + "/")
        return f'''<a class="{cls}" href="{url}">
<div class="pn-thumb">{thumb}</div>
<div class="pn-text"><span class="label">{label}</span><span class="title">{E(q["title"])}</span></div>
</a>'''
    tags = " · ".join(t.upper() for t in p["tags"])
    prev_html = pn(prev, "← " + prev["num"] + " · PREVIOUS", False)
    next_html = pn(nxt, "NEXT · " + nxt["num"] + " →", True)
    contact_html = contact(p["fm"].get("contact_title") or SITE["contact"].get("project_title"))
    sec_link = home + "#" + sec["id"]
    sec_label = E(sec.get("label", sec["title"]))
    body = f'''<main id="main" class="wrap project">
<a class="crumb" href="{sec_link}">← {sec_label} / {p["num"]}</a>
{hero}
<div class="proj-cols">
<div class="proj-main">
<div class="tags">{E(tags)}</div>
<h1>{E(p["title"])}</h1>
<p class="lead">{E(p["teaser"])}</p>
<div class="prose">{markdown(p["body"])}</div>
</div>
<aside class="proj-aside">{meta}{links}</aside>
</div>
{gallery(p)}
<nav class="pn" aria-label="More projects">
{prev_html}
{next_html}
</nav>
<div class="all-work"><a class="mono muted" href="{sec_link}">All {E(sec["title"].lower())} ({len(projects):02d})</a></div>
</main>
{contact_html}'''
    out = DIST / "work" / p["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(root, p["title"], p["teaser"], body, active=sec["id"], lightbox=True, canonical=f"work/{p['slug']}/"), encoding="utf-8")

def build_simple(name, active, root="../"):
    fm, body = read_doc(CONTENT / f"{name}.md")
    lead = f'<p class="lead">{E(fm["lead"])}</p>' if fm.get("lead") else ""
    content = f'''<main id="main" class="wrap simple">
<div class="kicker">{E(fm.get("kicker", ""))}</div>
<h1>{E(fm.get("title", name.title()))}</h1>
{lead}
<div class="prose">{markdown(body)}</div>
</main>
{contact()}'''
    if name == "404":
        (DIST / "404.html").write_text(page(root, fm.get("title", "Not found"), "", content), encoding="utf-8")
        return
    out = DIST / name / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(root, fm.get("title", name.title()), fm.get("lead", ""), content, active=active, canonical=f"{name}/"), encoding="utf-8")

def build_sitemap(projects):
    base = SITE.get("base_url", "").rstrip("/")
    if not base:
        return
    urls = [""] + ["about/"] + [f"work/{p['slug']}/" for p in projects]
    xml = "".join(f"<url><loc>{E(base)}/{u}</loc></url>" for u in urls)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{xml}</urlset>\n', encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(STATIC, DIST / "static")
    sections = [(sec, load_projects(sec)) for sec in SECTIONS]
    projects = [p for _, projs in sections for p in projs]
    seen = {}
    for p in projects:
        if p["slug"] in seen:
            sys.exit(f"Two projects share the web address work/{p['slug']}/: {seen[p['slug']]} and {p['folder']}. Rename one folder.")
        seen[p["slug"]] = p["folder"]
        publish_images(p)
    build_home(sections)
    for _, projs in sections:
        for i in range(len(projs)):
            build_project(projs, i)
    build_simple("about", "about")
    if (CONTENT / "404.md").exists():
        build_simple("404", None, root="/")
    build_sitemap(projects)
    n_img = sum(len(p["images"]) for p in projects)
    counts = ", ".join(f"{len(projs)} {sec['title'].lower()}" for sec, projs in sections)
    print(f"Built {len(projects)} projects ({counts}), {n_img} images{'' if Image else ' (Pillow not installed: images copied unresized)'} → {DIST}")


if __name__ == "__main__":
    main()
