"""
Automated static checks for the personal website (TSIS #01, Task 6).

Run from the repository root:
    py tests/check.py

Uses only the Python standard library. Exit code 0 = all checks passed.
"""
import json
import pathlib
import re
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1251
PAGES = ["index.html", "education.html", "courses.html", "activities.html",
         "projects.html", "contact.html", "404.html"]
LANGS = ["kk", "ru"]

results = []  # (test id, name, passed, details)


def check(test_id, name, passed, details=""):
    results.append((test_id, name, bool(passed), details))


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []          # (tag, attrs dict)
        self.text_stack = []
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def parse(page):
    p = PageParser()
    p.feed((ROOT / page).read_text(encoding="utf-8"))
    return p


def load_dict(lang):
    src = (ROOT / "i18n" / (lang + ".js")).read_text(encoding="utf-8")
    body = src[src.index("= {") + 2: src.rindex("}") + 1]
    return json.loads(body)


def keys_of(parsed):
    keys = set()
    for _, a in parsed.tags:
        if "data-i18n" in a:
            keys.add(a["data-i18n"])
        if "data-i18n-attr" in a:
            for pair in a["data-i18n-attr"].split(";"):
                keys.add(pair.split(":", 1)[1].strip())
    return keys


# ---------- S-01 … S-06: structure, accessibility basics ----------
parsed = {p: parse(p) for p in PAGES}
raw = {p: (ROOT / p).read_text(encoding="utf-8") for p in PAGES}

bad = [p for p in PAGES if not raw[p].startswith("<!DOCTYPE html>") or '<meta charset="utf-8">' not in raw[p]
       or not re.search(r'<html lang="(en|kk|ru)">', raw[p])]
check("S-01", "Every page has doctype, UTF-8 and <html lang>", not bad, ", ".join(bad))

bad = [p for p in PAGES if sum(1 for t, _ in parsed[p].tags if t == "h1") != 1]
check("S-02", "Exactly one <h1> per page", not bad, ", ".join(bad))

titles = [parsed[p].title.strip() for p in PAGES]
check("S-03", "Every page has a unique, non-empty <title>",
      all(titles) and len(set(titles)) == len(titles), "; ".join(titles))

bad = [p for p in PAGES if not any(t == "meta" and a.get("name") == "description" and a.get("content")
                                   for t, a in parsed[p].tags)]
check("S-04", "Every page has a meta description", not bad, ", ".join(bad))

bad = [p for p in PAGES for t, a in parsed[p].tags if t == "img" and not a.get("alt")]
check("S-05", "Every <img> has non-empty alt text", not bad, ", ".join(bad))

need = {"header", "nav", "main", "footer"}
bad = [p for p in PAGES if not need <= {t for t, _ in parsed[p].tags}]
check("S-06", "Landmarks header/nav/main/footer and skip link on every page",
      not bad and all('class="skip-link"' in raw[p] for p in PAGES), ", ".join(bad))

# ---------- S-07: security / CSP compatibility ----------
inline = [p for p in PAGES for t, a in parsed[p].tags
          if (t == "script" and "src" not in a) or "style" in a or any(k.startswith("on") for k in a)]
js_html = [f.name for f in (ROOT / "js").glob("*.js") if "innerHTML" in f.read_text(encoding="utf-8")]
check("S-07", "No inline scripts/styles/handlers; JS never uses innerHTML", not inline and not js_html,
      ", ".join(inline + js_html))

# ---------- S-08 … S-10: translations ----------
used = set().union(*(keys_of(parsed[p]) for p in PAGES))
dicts = {lang: load_dict(lang) for lang in LANGS}
missing = {lang: sorted(used - set(d)) for lang, d in dicts.items()}
check("S-08", "Every data-i18n key exists in kk.js and ru.js", not any(missing.values()),
      json.dumps(missing, ensure_ascii=False))

empty = {lang: [k for k, v in d.items() if not v.strip()] for lang, d in dicts.items()}
check("S-09", "No empty translations", not any(empty.values()), json.dumps(empty, ensure_ascii=False))

kk_letters = set("әғқңөұүһі")
kk_text = " ".join(dicts["kk"].values()).lower()
check("S-10", "Kazakh dictionary really contains Kazakh letters (ә ғ қ ң ө ұ ү і)",
      len(kk_letters & set(kk_text)) >= 8, "found: " + "".join(sorted(kk_letters & set(kk_text))))

# ---------- S-11: internal links ----------
broken = []
for p in PAGES:
    for t, a in parsed[p].tags:
        href = a.get("href") if t in ("a", "link") else a.get("src") if t in ("img", "script") else None
        if not href or re.match(r"^(https?:|mailto:|tel:)", href):
            continue
        path, _, anchor = href.partition("#")
        target = (ROOT / path.lstrip("/")) if path else ROOT / p
        if not target.exists():
            broken.append(p + " -> " + href)
        elif anchor and ('id="%s"' % anchor) not in target.read_text(encoding="utf-8", errors="ignore"):
            broken.append(p + " -> " + href + " (anchor)")
check("S-11", "All internal links, scripts, styles and images exist", not broken, "; ".join(broken))

# ---------- S-12: page weight ----------
heavy = []
for p in PAGES:
    total = len(raw[p].encode("utf-8"))
    for t, a in parsed[p].tags:
        ref = a.get("href") if t == "link" and a.get("rel") == "stylesheet" else a.get("src") if t in ("img", "script") else None
        if ref and not ref.startswith("http"):
            total += (ROOT / ref.lstrip("/")).stat().st_size
    if total > 1_000_000:
        heavy.append("%s %d KB" % (p, total // 1024))
check("S-12", "Each page (HTML+CSS+JS+images) is under 1 MB", not heavy, ", ".join(heavy))

# ---------- S-13: colour contrast of design tokens ----------
css = (ROOT / "css" / "styles.css").read_text(encoding="utf-8")
light = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", css.split("@media (prefers-color-scheme: dark)")[0]))
dark_block = css.split("@media (prefers-color-scheme: dark)")[1].split("}\n}")[0]
dark = {**light, **dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", dark_block))}


def lum(hex_):
    c = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


low = []
for name, theme in (("light", light), ("dark", dark)):
    for fg in ("text", "muted", "accent", "accent-2"):
        for bg in ("bg", "surface", "surface-2"):
            r = ratio(theme[fg], theme[bg])
            if r < 4.5:
                low.append("%s %s/%s %.2f" % (name, fg, bg, r))
check("S-13", "Text colour tokens have contrast >= 4.5:1 in light and dark themes", not low, "; ".join(low))

# ---------- S-14: privacy ----------
public = "".join(raw.values()) + "".join((ROOT / "i18n" / (l + ".js")).read_text(encoding="utf-8") for l in LANGS)
patterns = {
    "student ID": r"\b\d{2}B\d{6}\b",
    "phone number": r"\+?7[\s(-]*\d{3}[\s)-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}",
    "date of birth": r"2006-11-13|13\.11\.2006",
    "GPA": r"\bGPA\b",
}
found = [name for name, rx in patterns.items() if re.search(rx, public)]
check("S-14", "No student ID, phone, birth date or GPA in public files", not found, ", ".join(found))

# ---------- report ----------
width = max(len(n) for _, n, _, _ in results)
for tid, name, ok, details in results:
    print("%s  %-*s  %s" % (tid, width, name, "PASS" if ok else "FAIL"))
    if not ok and details:
        print("       " + details)
failed = sum(1 for r in results if not r[2])
print("\n%d checks, %d passed, %d failed" % (len(results), len(results) - failed, failed))
sys.exit(1 if failed else 0)
