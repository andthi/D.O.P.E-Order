#!/usr/bin/env python3
"""Build manuel.html (FR) and manual.html (EN) from the Markdown manuals.

FR source: docs/MODE_EMPLOI.md of the firmware repo (andthi/D.O.P.E).
EN source: _src/manual_en.md (translation kept in this repo).

usage: python3 _src/build_manual.py --fr <firmware>/docs/MODE_EMPLOI.md
"""
import argparse, html, os, re, unicodedata

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LANG = {
    "fr": dict(
        out="manuel.html", other="manual.html", other_code="en", img="manuel/",
        title="Mode d'emploi D.O.P.E",
        desc="Mode d'emploi illustré de D.O.P.E, calculateur balistique sur écran à encre électronique : profils, vent, carte DOPE, calage, stages NRL Hunter et PRS, mises à jour.",
        back="← Précommande D.O.P.E", h1="D.O.P.E<br>Mode d'emploi",
        intro=["D.O.P.E est un calculateur balistique autonome sur écran à encre électronique : carte de hausses, appel de vent, stages NRL Hunter et PRS.",
               "Il fonctionne sans téléphone, sans réseau et sans télémètre connecté. La radio reste coupée, sauf pendant une mise à jour par Wi-Fi."],
        warn="D.O.P.E est une aide au tir. Validez toujours vos hausses sur papier, à des distances connues.",
        hero_alt="La carte DOPE sur l'appareil", toc="Sommaire", switch="Langue",
        foot="D.O.P.E — calculateur balistique sur écran à encre électronique. Captures d'écran tirées du simulateur de l'application.",
        nav=[("./", "Précommande"), ("cgv.html", "Conditions générales de vente"), ("confidentialite.html", "Confidentialité"), ("mentions-legales.html", "Mentions légales")],
        fw_old="**Avec un fichier `firmware.bin`**, sans Internet :",
        fw_new="**Avec un fichier `firmware.bin`**, sans Internet : téléchargez d'abord le dernier [firmware.bin](FWLINK) sur votre téléphone ou votre ordinateur, puis installez-le de l'une de ces deux façons :",
        version="version",
    ),
    "en": dict(
        out="manual.html", other="manuel.html", other_code="fr", img="manuel/en/",
        title="D.O.P.E user manual",
        desc="Illustrated user manual of D.O.P.E, a ballistic calculator on an e-paper screen: profiles, wind, DOPE card, truing, NRL Hunter and PRS stages, updates.",
        back="← D.O.P.E pre-order", h1="D.O.P.E<br>User manual",
        intro=["D.O.P.E is a stand-alone ballistic calculator on an e-paper screen: come-up card, wind call, NRL Hunter and PRS stages.",
               "It works without a phone, without a network and without a connected rangefinder. The radio stays off, except during a Wi-Fi update."],
        warn="D.O.P.E is a shooting aid. Always confirm your come-ups on paper, at known distances.",
        hero_alt="The DOPE card on the device", toc="Contents", switch="Language",
        foot="D.O.P.E — ballistic calculator on an e-paper screen. Screenshots taken from the app simulator.",
        nav=[("./", "Pre-order (French)"), ("cgv.html", "Terms of sale (French)"), ("confidentialite.html", "Privacy (French)"), ("mentions-legales.html", "Legal notice (French)")],
        fw_old="**With a `firmware.bin` file**, without Internet:",
        fw_new="**With a `firmware.bin` file**, without Internet: first download the latest [firmware.bin](FWLINK) to your phone or computer, then install it in one of these two ways:",
        version="version",
    ),
}


def slug(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 \-]", "", s).strip().replace(" ", "-")
    return re.sub(r"-+", "-", s)


def inline(t, L):
    codes = []
    def keep(m):
        codes.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        return "\x00%d\x00" % (len(codes) - 1)
    t = re.sub(r"`([^`]+)`", keep, t)
    t = html.escape(t, quote=False)
    def link(m):
        text, url = m.group(1), m.group(2)
        if url == "FWLINK":
            return '<a id="fw" href="firmware/latest.json" download="firmware.bin">%s</a><span id="fw-v"></span>' % text
        if url.startswith("#"):
            url = "#" + slug(url[1:])
        return '<a href="%s">%s</a>' % (url, text)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], t)


def img_src(src, L):
    return L["img"] + src[len("manuel/"):] if src.startswith("manuel/") else src


def figure(alt, src, cap, L, cls=""):
    c = ' class="%s"' % cls if cls else ""
    return '<figure%s><img loading="lazy" alt="%s" src="%s"><figcaption>%s</figcaption></figure>' % (
        c, html.escape(alt), img_src(src, L), inline(cap, L))


IMG = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)$")


def convert(md, L):
    md = md.replace(L["fw_old"], L["fw_new"])
    lines = md.split("\n")
    # body starts after the first horizontal rule (title, intro and contents are in the hero)
    start = lines.index("---") + 1
    # drop the closing italic line after the last rule
    end = len(lines)
    last = max(i for i, l in enumerate(lines) if l == "---")
    if all(not l.strip() or l.startswith("*") for l in lines[last + 1:]):
        end = last
    lines = lines[start:end]

    out, toc, i, open_sec = [], [], 0, False
    def para_end(j):
        return j >= len(lines) or not lines[j].strip()
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l == "---":
            i += 1; continue
        m = re.match(r"^## (\d+)\. (.+)$", l)
        if m:
            if open_sec: out.append("</div></section>")
            n, t = m.groups(); sid = slug(n + " " + t)
            toc.append((sid, n, t))
            out.append('<section class="band"><div class="wrap"><h2 id="%s"><span class="n">%s</span>%s</h2>' % (sid, n, inline(t, L)))
            open_sec = True; i += 1; continue
        m = re.match(r"^(###|####) (.+)$", l)
        if m:
            h = "h3" if m.group(1) == "###" else "h4"
            out.append('<%s id="%s">%s</%s>' % (h, slug(m.group(2)), inline(m.group(2), L), h))
            i += 1; continue
        m = IMG.match(l)
        if m:
            out.append('<div class="shots one">%s</div>' % figure(m.group(1), m.group(2), m.group(1), L)); i += 1; continue
        m = re.match(r'^<img src="([^"]+)" alt="([^"]+)"[^>]*>$', l)
        if m:
            out.append('<div class="shots one">%s</div>' % figure(m.group(2), m.group(1), m.group(2), L, "portrait")); i += 1; continue
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], rows[2:]
            if all(IMG.match(c) for r in body for c in r):
                figs = []
                for r in body:
                    for k, c in enumerate(r):
                        a, s = IMG.match(c).groups()
                        figs.append(figure(a, s, head[k] or a, L))
                out.append('<div class="shots">%s</div>' % "".join(figs))
            else:
                t = ['<div class="scroll"><table>', "<thead><tr>" + "".join("<th>%s</th>" % inline(c, L) for c in head) + "</tr></thead>", "<tbody>"]
                for r in body:
                    t.append("<tr>" + "".join("<td>%s</td>" % inline(c, L) for c in r) + "</tr>")
                t.append("</tbody></table></div>")
                out.append("\n".join(t))
            continue
        if re.match(r"^(- |\d+\. )", l):
            tag = "ul" if l.startswith("- ") else "ol"
            items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i])); i += 1
            out.append("<%s>\n%s\n</%s>" % (tag, "\n".join("<li>%s</li>" % inline(x, L) for x in items), tag))
            continue
        if l.startswith(">"):
            out.append("<blockquote><p>%s</p></blockquote>" % inline(l.lstrip("> "), L)); i += 1; continue
        buf = []
        while not para_end(i) and not lines[i].startswith(("#", "|", "- ", "!", "<img")):
            buf.append(lines[i]); i += 1
        if not buf:
            raise SystemExit("cannot parse line: " + l)
        out.append("<p>%s</p>" % inline(" ".join(buf), L))
    if open_sec: out.append("</div></section>")
    return "\n".join(out), toc


def page(md, code):
    L = LANG[code]
    body, toc = convert(md, L)
    css = open(os.path.join(SITE, "_src", "manual.css"), encoding="utf-8").read()
    toc_html = "\n".join('<a href="#%s"><b>%s</b> %s</a>' % (s, n, inline(t, L)) for s, n, t in toc)
    nav = "".join('<a href="%s">%s</a>' % (h, t) for h, t in L["nav"])
    sw = '<a href="manuel.html" hreflang="fr" lang="fr"%s>FR</a><a href="manual.html" hreflang="en" lang="en"%s>EN</a>' % (
        ' aria-current="page"' if code == "fr" else "", ' aria-current="page"' if code == "en" else "")
    return f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(L['title'])}</title>
<meta name="description" content="{html.escape(L['desc'])}">
<link rel="alternate" hreflang="fr" href="manuel.html">
<link rel="alternate" hreflang="en" href="manual.html">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="stylesheet" href="fonts/fonts.css">
<link rel="stylesheet" href="fonts/plex-sans.css">
<style>
{css.strip()}
</style>
</head>
<body>
<!-- generated by _src/build_manual.py: edit the Markdown source, not this file -->

<header class="band hero">
  <div class="wrap">
    <div>
      <div class="top"><a class="back" href="./">{L['back']}</a><nav class="lang" aria-label="{L['switch']}">{sw}</nav></div>
      <h1>{L['h1']}</h1>
      <p>{L['intro'][0]}</p>
      <p>{L['intro'][1]}</p>
      <p class="warn">{L['warn']}</p>
    </div>
    <div class="device"><img src="{L['img']}03_dope_carte.png" alt="{html.escape(L['hero_alt'])}"></div>
  </div>
</header>

<nav class="band toc" style="padding-block:22px" aria-label="{L['toc']}">
  <div class="wrap">
{toc_html}
  </div>
</nav>

{body}

<footer class="band" style="padding-block:28px"><div class="wrap">{L['foot']}
<nav>{nav}</nav></div></footer>

<script>
  // link to the latest published firmware (firmware/latest.json)
  fetch("firmware/latest.json").then(r => r.json()).then(j => {{
    const a = document.getElementById("fw");
    if (!a) return;
    a.href = "firmware/" + j.url.split("/").pop();
    document.getElementById("fw-v").textContent = " ({L['version']} " + j.version + ")";
  }}).catch(() => {{}});
</script>
</body>
</html>
"""


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fr", required=True, help="docs/MODE_EMPLOI.md of the firmware repo")
    a = ap.parse_args()
    srcs = {"fr": open(a.fr, encoding="utf-8").read(),
            "en": open(os.path.join(SITE, "_src", "manual_en.md"), encoding="utf-8").read()}
    for code, md in srcs.items():
        if "xteink" in md.lower().split("\n---\n", 1)[1].rsplit("\n---\n", 1)[0]:
            raise SystemExit(code + ": the manual body names the device brand")
        with open(os.path.join(SITE, LANG[code]["out"]), "w", encoding="utf-8") as f:
            f.write(page(md, code))
        print("wrote", LANG[code]["out"])
