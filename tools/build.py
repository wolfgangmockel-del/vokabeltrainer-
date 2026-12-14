"""Builds the three vocab trainers from src/ and the CSV lists.

Run from the repository root:  python3 tools/build.py
Outputs: ./ (Startseite mit Menü), ./englisch/, ./kroatisch/, ./spanisch/,
./alltag/ (300 Alltagswörter in drei Sprachen), ./kfz/ (Kfz-Gutachter-Lerntrainer aus src/kfz.html)
"""
import csv
import json
import os

from PIL import Image, ImageDraw, ImageFont

APPS = [
    dict(code="en", out="englisch", csv="vokabeln.csv", name="Englisch", tts="en-GB",
         title="Grundwortschatz 2000", short="Englisch", key="gws2000.v1", cache="gws2000",
         label="EN·DE", light="#1f4fb5", dark="#7aa2ff", dark_ink="#0b1430"),
    dict(code="hr", out="kroatisch", csv="vokabeln-hr.csv", name="Kroatisch", tts="hr-HR",
         title="Kroatisch A2", short="Kroatisch", key="vokabeln.hr.v1", cache="kroatisch",
         label="HR·DE", light="#b3262e", dark="#ff8f8f", dark_ink="#2b0b0d"),
    dict(code="es", out="spanisch", csv="vokabeln-es.csv", name="Spanisch", tts="es-ES",
         title="Spanisch A2", short="Spanisch", key="vokabeln.es.v1", cache="spanisch",
         label="ES·DE", light="#a34a06", dark="#f6ad55", dark_ink="#2b1600"),
    dict(code="all", out="alltag", csv="vokabeln-alltag.csv", name="Alle drei", tts="", multi=True,
         title="Alltag 300", short="Alltag", key="vokabeln.alltag.v1", cache="alltag",
         label="3×", light="#1d6b4f", dark="#6fd3a8", dark_ink="#062218"),
]
VERSION = "6"
KFZ = dict(out="kfz", title="Kfz-Gutachter", short="Kfz-Gutachter", key="kfz.gutachter.v1",
           light="#0e6170", label="KFZ", blurb="Fachbegriffe: Schadensklassen, WBW, Restwert, Minderwert …")
SPEECH = {"en": ("Englisch", "en-GB"), "hr": ("Kroatisch", "hr-HR"), "es": ("Spanisch", "es-ES")}
BLURB = {"en": "Grundwortschatz 2000 · 1796 Einträge", "hr": "A2 · 1200 Vokabeln und 300 Redewendungen",
         "es": "A2 · 1200 Vokabeln und 300 Redewendungen", "all": "Deutsch → Englisch · Kroatisch · Spanisch"}


def rel(frm, to):
    """Link from one folder ("." = Startseite) to another app's folder."""
    target = "" if to == "." else to + "/"
    return ("" if frm == "." else "../") + target or "./"


def menu(frm, start=False):
    home = ' aria-current="page"' if frm == "." else ""
    items = [] if start else [f'<a href="{rel(frm, ".")}"{home}>🏠 Startseite<small>alle Trainer</small></a>']
    for x in sorted(APPS, key=lambda x: not x.get("multi")):
        if start and x.get("multi"):
            continue
        cur = ' aria-current="page"' if x["out"] == frm else ""
        cls = ' class="special"' if x.get("multi") else ""
        label = "🌍 Alltag 300" if x.get("multi") else x["name"]
        extra = f' data-key="{x["key"]}"' if start else ""
        items.append(f'<a{cls} href="{rel(frm, x["out"])}"{cur}{extra}>{label}<small>{BLURB[x["code"]]}</small></a>')
    cur = ' aria-current="page"' if frm == KFZ["out"] else ""
    extra = f' data-key="{KFZ["key"]}"' if start else ""
    items.append(f'<a href="{rel(frm, KFZ["out"])}"{cur}{extra}>🚗 {KFZ["title"]}<small>{KFZ["blurb"]}</small></a>')
    return "\n    ".join(items)


def links(a):
    if a.get("multi"):
        others = "".join(f'<a class="linkbtn" href="{rel(a["out"], x["out"])}">{x["name"]}</a>'
                         for x in APPS if not x.get("multi"))
        return ('<div class="panel links"><h2>Die großen Trainer</h2><div class="row">' + others + '</div></div>')
    return (f'<a class="linkbtn" href="{rel(a["out"], "alltag")}">🌍 Alltag 300 in drei Sprachen'
            '<small>Deutsch → Englisch · Kroatisch · Spanisch</small></a>')


def multi_data(path):
    rows = list(csv.reader(open(path, encoding="utf-8"), delimiter=";"))[1:]
    groups = []
    for r in rows:
        if r[4] not in groups:
            groups.append(r[4])
    data = {}
    for i, code in enumerate(("en", "hr", "es")):
        name, tts = SPEECH[code]
        data[code] = dict(name=name, title="Alltag 300", tts=tts, rec=tts, groups=groups,
                          words=[[r[1 + i], r[0], groups.index(r[4])] for r in rows])
    data["all"] = dict(name="Alle drei", title="Alltag 300", tts="", rec="", groups=groups, multi=["en", "hr", "es"],
                       words=[[[r[1], r[2], r[3]], r[0], groups.index(r[4])] for r in rows])
    return data, len(rows)


def load_words(path):
    rows = list(csv.reader(open(path, encoding="utf-8"), delimiter=";"))[1:]
    groups, words = [], []
    for r in rows:
        if len(r) >= 5:  # Kroatisch/Spanisch: Wort;Deutsch;Teil;Nr;Kapitel
            g = r[4]
            if g not in groups:
                groups.append(g)
            words.append([r[0], r[1], groups.index(g)])
        else:  # Englisch: Englisch;Deutsch;Seite
            words.append([r[0], r[1]])
    return words, groups


def icon(path, n, label, color):
    im = Image.new("RGB", (n, n), color)
    d = ImageDraw.Draw(im)
    m = n * 0.2
    d.rounded_rectangle([m, m * 1.15, n - m, n - m * 1.15], radius=n * 0.04, fill="#ffffff")
    d.line([m, n * 0.42, n - m, n * 0.42], fill="#e8a3a3", width=max(2, n // 60))
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", int(n * 0.2))
    except OSError:
        f = ImageFont.load_default()
    d.text((n / 2, n * 0.6), label, fill="#1b2433", font=f, anchor="mm")
    im.save(path)


def main():
    app = open("src/app.html", encoding="utf-8").read()
    sw = open("src/sw.js", encoding="utf-8").read()
    for a in APPS:
        os.makedirs(a["out"], exist_ok=True)
        if a.get("multi"):
            data, count = multi_data(a["csv"])
            extra = 'window.VOCAB_DEFAULT="all";\n'
        else:
            words, groups = load_words(a["csv"])
            data = {a["code"]: dict(name=a["name"], title=a["title"], tts=a["tts"], rec=a["tts"],
                                    words=words, groups=groups)}
            count, extra = len(words), ""
        with open(os.path.join(a["out"], "vocab.js"), "w", encoding="utf-8") as f:
            f.write("window.VOCAB=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n" + extra)
        accent = ("" if a["code"] == "en" else
                  f':root{{--accent:{a["light"]}}}'
                  f'@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--accent:{a["dark"]};--accent-ink:{a["dark_ink"]}}}}}'
                  f':root[data-theme="dark"]{{--accent:{a["dark"]};--accent-ink:{a["dark_ink"]}}}\n')
        html = (app.replace("{{TITLE}}", a["title"]).replace("{{THEME}}", a["light"])
                .replace("{{STORAGE_KEY}}", a["key"]).replace("{{ACCENT_CSS}}", accent)
                .replace("{{LINKS}}", links(a)).replace("{{MENU}}", menu(a["out"])))
        open(os.path.join(a["out"], "index.html"), "w", encoding="utf-8").write(html)
        open(os.path.join(a["out"], "sw.js"), "w", encoding="utf-8").write(
            sw.replace("{{CACHE}}", f'{a["cache"]}-v{VERSION}'))
        manifest = dict(name=a["title"], short_name=a["short"], start_url="./", scope="./",
                        display="standalone", background_color="#eef0f3", theme_color=a["light"], lang="de",
                        icons=[dict(src=f"icon-{n}.png", sizes=f"{n}x{n}", type="image/png", purpose="any maskable")
                               for n in (192, 512)])
        with open(os.path.join(a["out"], "manifest.webmanifest"), "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
        for n in (192, 512):
            icon(os.path.join(a["out"], f"icon-{n}.png"), n, a["label"], a["light"])
        print(a["out"], count, "Einträge")
    build_kfz(sw)
    build_start(sw)


def build_kfz(sw):
    """Kfz-Gutachter: eigene Seite (Inhalte stehen direkt in src/kfz.html), gleiche Hülle wie die Trainer."""
    a = KFZ
    os.makedirs(a["out"], exist_ok=True)
    html = open("src/kfz.html", encoding="utf-8").read().replace("{{MENU}}", menu(a["out"]))
    open(os.path.join(a["out"], "index.html"), "w", encoding="utf-8").write(html)
    open(os.path.join(a["out"], "sw.js"), "w", encoding="utf-8").write(
        sw.replace("{{CACHE}}", f'kfz-v{VERSION}').replace(',"vocab.js"', ""))
    manifest = dict(name=a["title"], short_name=a["short"], start_url="./", scope="./",
                    display="standalone", background_color="#eef0f3", theme_color=a["light"], lang="de",
                    icons=[dict(src=f"icon-{n}.png", sizes=f"{n}x{n}", type="image/png", purpose="any maskable")
                           for n in (192, 512)])
    with open(os.path.join(a["out"], "manifest.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    for n in (192, 512):
        icon(os.path.join(a["out"], f"icon-{n}.png"), n, a["label"], a["light"])
    print(a["out"], "Kfz-Gutachter")


def build_start(sw):
    """Startseite: großer Button für Alltag 300, darunter das Menü mit allen Trainern."""
    html = open("src/start.html", encoding="utf-8").read().replace("{{MENU}}", menu(".", start=True))
    open("index.html", "w", encoding="utf-8").write(html)
    open("sw.js", "w", encoding="utf-8").write(
        sw.replace("{{CACHE}}", f"start-v{VERSION}").replace(',"vocab.js"', ""))
    manifest = dict(name="Vokabeltrainer", short_name="Vokabeln", start_url="./", scope="./",
                    display="standalone", background_color="#eef0f3", theme_color="#1f4fb5", lang="de",
                    icons=[dict(src=f"icon-{n}.png", sizes=f"{n}x{n}", type="image/png", purpose="any maskable")
                           for n in (192, 512)])
    with open("manifest.webmanifest", "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    for n in (192, 512):
        icon(f"icon-{n}.png", n, "DE", "#1f4fb5")
    print(". Startseite")


if __name__ == "__main__":
    main()
