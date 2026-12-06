"""
Builds the submission report (01_Report.pdf) from the Markdown files in docs/.

Usage (from the repository root):
    py tools/build_report.py <student-id> <output-folder>

The student ID is passed on the command line, so it is never stored in the public repository.
The script writes report.html to the output folder and prints it to 01_Report.pdf with
headless Chrome. Diagrams are drawn by Mermaid 10.9.1 loaded from cdn.jsdelivr.net.
"""
import html, re, sys, pathlib, subprocess

REPO = pathlib.Path(__file__).resolve().parent.parent
STUDENT_ID = sys.argv[1]
OUT_DIR = pathlib.Path(sys.argv[2]).resolve()
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT = OUT_DIR / "report.html"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
DOCS = REPO / "docs"
ORDER = ["01-requirements.md", "02-content-privacy.md", "03-design.md", "07-implementation.md",
         "05-testing.md", "06-agentic-review.md", "04-ai-log.md", "08-launch.md", "09-reflection.md"]


def inline(s):
    s = html.escape(s, quote=False)
    codes = []
    s = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or "\x00%d\x00" % (len(codes) - 1), s)
    # ![alt](path) -> screenshot from docs/ (path relative to docs/)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: '<img class="shot" alt="%s" src="%s">'
               % (m.group(1), (DOCS / m.group(2)).resolve().as_uri()), s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[TODO[^\]]*\]", lambda m: '<mark>%s</mark>' % m.group(0), s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: "<code>%s</code>" % codes[int(m.group(1))], s)
    return s


def md(text):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            lang = ln[3:].strip(); buf = []; i += 1
            while not lines[i].startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1
            body = "\n".join(buf)
            out.append('<pre class="mermaid">%s</pre>' % html.escape(body) if lang == "mermaid"
                       else "<pre><code>%s</code></pre>" % html.escape(body))
            continue
        m = re.match(r"(#{1,4}) (.*)", ln)
        if m:
            lvl = len(m.group(1)); out.append("<h%d>%s</h%d>" % (lvl, inline(m.group(2)), lvl)); i += 1; continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[1:] if not re.match(r"^:?-+:?$", r[0] or "-")]
            t = "<table><thead><tr>%s</tr></thead><tbody>" % "".join("<th>%s</th>" % inline(c) for c in head)
            t += "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in body)
            out.append(t + "</tbody></table>"); continue
        if ln.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip("> ")); i += 1
            out.append("<blockquote>%s</blockquote>" % inline(" ".join(buf))); continue
        if re.match(r"^(\s*)([-*]|\d+\.) ", ln):
            ordered = bool(re.match(r"^\s*\d+\.", ln)); tag = "ol" if ordered else "ul"; items = []
            while i < len(lines) and (re.match(r"^\s*([-*]|\d+\.) ", lines[i]) or (lines[i].startswith("   ") and lines[i].strip())):
                if re.match(r"^\s*([-*]|\d+\.) ", lines[i]):
                    items.append(re.sub(r"^\s*([-*]|\d+\.) ", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % inline(x) for x in items), tag)); continue
        if not ln.strip():
            i += 1; continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|```|\s*([-*]|\d+\.) )", lines[i]):
            buf.append(lines[i]); i += 1
        out.append("<p>%s</p>" % inline(" ".join(buf)))
    return "\n".join(out)


sections = []
for name in ORDER:
    text = (DOCS / name).read_text(encoding="utf-8")
    if name == "09-reflection.md":
        text = re.sub(r"^> DRAFT.*\n", "", text, flags=re.M)
    body = md(text)
    if name == "03-design.md":
        seq = (DOCS / "diagrams" / "sequence-language-switch.mmd").read_text(encoding="utf-8")
        comp = (DOCS / "diagrams" / "components.mmd").read_text(encoding="utf-8")
        body += ("<h2>6. UML diagrams</h2><h3>6.1 Sequence diagram — language switching (US-02)</h3>"
                 '<pre class="mermaid">%s</pre><h3>6.2 Component diagram</h3><pre class="mermaid">%s</pre>'
                 "<p class=\"note\">Editable sources: <code>docs/diagrams/sequence-language-switch.mmd</code>, "
                 "<code>docs/diagrams/components.mmd</code> (Mermaid) and <code>docs/diagrams/use-case.puml</code> (PlantUML use-case diagram).</p>"
                 % (html.escape(seq), html.escape(comp)))
    sections.append('<section class="doc">%s</section>' % body)

toc = "".join("<li>%s</li>" % t for t in [
    "T1. Requirements baseline and Agile plan", "T2. Content, privacy and ethical review", "T3. Software design and UML",
    "T4–T5. Implementation and three-language experience", "T6. Testing, security and quality",
    "T7. Agentic code review", "T7. AI workflow log", "T8. Deployment and launch", "Reflection"])

page = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>01_Report — TSIS 1</title>
<style>
@page { size: A4; margin: 18mm 16mm; }
body { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1a1c23; }
h1 { font-size: 18pt; color: #a50044; border-bottom: 2px solid #a50044; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 13.5pt; color: #004d98; margin-top: 18px; }
h3 { font-size: 11.5pt; margin-top: 14px; }
section.doc { page-break-before: always; }
table { border-collapse: collapse; width: 100%%; margin: 8px 0 12px; font-size: 9pt; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 1px solid #c9c6bd; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #f3f1ec; }
code { font-family: Consolas, monospace; font-size: 8.8pt; background: #f3f1ec; padding: 0 3px; border-radius: 3px; }
pre { background: #f6f5f1; border: 1px solid #e3e0d8; padding: 8px; font-size: 8.5pt; white-space: pre-wrap; page-break-inside: avoid; }
pre.mermaid { background: #fff; border: 0; text-align: center; }
pre.mermaid svg { max-height: 230mm; width: auto; max-width: 100%%; }
blockquote { border-left: 3px solid #a50044; margin: 8px 0; padding: 4px 10px; color: #444; background: #fbf7f9; }
mark { background: #fff1a8; }
a { color: #004d98; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; }
.cover h1 { font-size: 26pt; border: 0; color: #1a1c23; margin: 0 0 6px; }
.cover .sub { font-size: 14pt; color: #a50044; margin: 0 0 40px; }
.cover table { width: auto; font-size: 11pt; } .cover td { border: 0; padding: 3px 18px 3px 0; }
.note { font-size: 9pt; color: #555; }
img.shot { display: block; max-width: 100%%; max-height: 115mm; border: 1px solid #c9c6bd; margin: 6px 0 2px; page-break-inside: avoid; }
</style></head><body>
<div class="cover">
<h1>Personal Website — Engineering Report</h1>
<p class="sub">Software Engineering · Teacher-Supervised Individual Study #01</p>
<table>
<tr><td>Student</td><td><strong>Makhanbetzhan Zhandos</strong></td></tr>
<tr><td>Student ID</td><td>%(sid)s</td></tr>
<tr><td>School / programme</td><td>SITE, Information Systems, 3rd year</td></tr>
<tr><td>Public URL</td><td>https://zhandos-makhanbetzhan.freepage.cc</td></tr>
<tr><td>Repository</td><td>https://github.com/zhandos5686/personal-website</td></tr>
<tr><td>Vibe-coding tool</td><td>Claude Code (desktop app), model Claude Opus 5.5</td></tr>
<tr><td>Date</td><td>%(date)s</td></tr>
</table>
<h2>Contents</h2><ol>%(toc)s</ol>
</div>
%(sections)s
<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
<script>mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "strict" });</script>
</body></html>"""
OUT.write_text(page % dict(toc=toc, sections="\n".join(sections), date="December 2026",
                           sid=html.escape(STUDENT_ID)), encoding="utf-8")
pdf = OUT_DIR / "01_Report.pdf"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                "--print-to-pdf=" + str(pdf), OUT.as_uri()], check=True, capture_output=True)
print("written", pdf)
