"""Build index.html from use-cases.md and step-by-step-guide.md.

Run from the repository root:  pip install markdown-it-py && python tools/build_site.py
"""
import re
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
md = MarkdownIt("commonmark").enable("table")
UC = {
    1: ("Office stationery", "Easy"),
    2: ("Software access", "Medium"),
    3: ("Team equipment", "Hard"),
    4: ("New starter onboarding", "Expert"),
}


def diagram():
    def box(x, y, w, h, name, note="", cls=""):
        cx = x + w / 2
        t = f'<rect class="b {cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>'
        ny = y + (24 if note else h / 2 + 5)
        t += f'<text class="n" x="{cx}" y="{ny}">{name}</text>'
        if note:
            t += f'<text class="s" x="{cx}" y="{y + 42}">{note}</text>'
        return t

    p = ['<figure class="flow"><svg viewBox="0 0 760 500" role="img" aria-label="Onboarding flow: approvals, then three parallel tasks, then three series tasks">'
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path class="ah" d="M0 0L10 5L0 10z"/></marker></defs>']
    p.append('<rect class="band" x="12" y="176" width="736" height="108" rx="8"/><rect class="band" x="12" y="316" width="736" height="108" rx="8"/>')
    for d in ("M178 116H200", "M368 116H390", "M558 116H580", "M474 88V52", "M664 88V52", "M664 144V176",
              "M380 284V316", "M244 380H268", "M492 380H516", "M380 424V448"):
        p.append(f'<path class="ln" d="{d}" marker-end="url(#ar)"/>')
    p.append(box(390, 12, 358, 40, "RITM Closed Incomplete, flow ends"))
    p.append('<text class="s l" x="484" y="74">rejected</text><text class="s l" x="674" y="74">rejected</text>')
    for x, a, b in ((12, "HR submits form", "one starter per RITM"), (202, "Build the plan", "custom action"),
                    (392, "Manager approves", "chosen line manager"), (582, "Security approves", "only if admin access")):
        p.append(box(x, 88, 166, 56, a, b))
    p.append('<text class="h" x="28" y="199">In parallel: all start together, the flow waits for all three</text>')
    p.append('<text class="h" x="28" y="339">In series: each starts when the one before it closes</text>')
    for x, a, b in ((28, "Prepare the laptop", "IT group for the office"), (270, "Set up the desk", "Nova Facilities"),
                    (518, "Create app accounts", "Nova App Support")):
        p.append(box(x, 212, 214, 56, a, b))
    for x, a, b in ((28, "Set up workstation", "IT group for the office"), (270, "Issue the badge", "Nova Security"),
                    (518, "Day-one orientation", "Nova HR")):
        p.append(box(x, 352, 214, 56, a, b))
    p.append(box(260, 448, 240, 40, "RITM Closed Complete", cls="end"))
    return "".join(p) + "</svg></figure>"


def render(text, key):
    """Markdown to HTML: scrollable tables, copy buttons, tick boxes on steps."""
    text = re.sub(r"```mermaid\n.*?\n```", "@@FLOW@@", text, flags=re.S)
    h = md.render(text).replace("<p>@@FLOW@@</p>", diagram())
    h = h.replace("<table>", '<div class="tw" tabindex="0"><table>').replace("</table>", "</table></div>")
    h = h.replace("<pre>", '<div class="code"><button type="button" class="copy">Copy</button><pre>').replace("</pre>", "</pre></div>")
    n = [0]

    def task(_):
        n[0] += 1
        return f'<li class="task"><label><input type="checkbox" data-k="{key}-t{n[0]}"> '

    h = re.sub(r"<li>\s*(?:<p>)?\[ \] ", task, h)
    h = re.sub(r'(<li class="task"><label>.*?)(?:</p>)?\s*</li>', r"\1</label></li>", h, flags=re.S)

    def step(m):
        num, title = m.group(1), m.group(2)[0].upper() + m.group(2)[1:]
        return (f'<div class="step" id="{key}-step{num}"><h2><span class="num">{num}</span>{title}</h2>'
                f'<label class="done"><input type="checkbox" data-k="{key}-s{num}" data-step="{key}"> Done</label></div>')

    return re.sub(r"<h2>Step (\d+): (.*?)</h2>", step, h)


def web(text):
    return (text.replace("in the [use case sheet](use-cases.md)", "in the [brief](#BRIEF)")
            .replace("in the sheet", "in the brief").replace("from the sheet", "from the brief")
            .replace("the sheet's", "the brief's"))


sheet = (ROOT / "use-cases.md").read_text(encoding="utf-8")
guide = (ROOT / "step-by-step-guide.md").read_text(encoding="utf-8")
coverage = sheet.split("\n## Coverage\n")[1]
brief = {int(m.group(1)): m.group(2) for m in
         re.finditer(r"^## Use case (\d): [^\n]*\n(.*?)(?=^## |\Z)", sheet, re.S | re.M)}
parts = re.split(r"^# (.*)$", guide, flags=re.M)
sec = {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}
start = sec["ServiceNow Request Management step-by-step guide"]
start = start[start.index("## How a request becomes work"):]
build = {int(k[9]): v for k, v in sec.items() if k.startswith("Use case ")}
fix = sec["Fix common problems"]
assert sorted(brief) == sorted(build) == [1, 2, 3, 4]

cards = "".join(
    f'<a class="row" href="#uc{i}"><span class="big">{i}</span><span><strong>{t}</strong><small>{d}</small></span>'
    f'<span class="lv">{lv}</span></a>'
    for i, (t, lv, d) in {
        1: (*UC[1], "Users, groups, catalog, category, containers, first flow and task"),
        2: (*UC[2], "UI policies, client scripts, user criteria, manager approval"),
        3: (*UC[3], "Multi-row variable set, script includes, GlideAjax, custom action"),
        4: (*UC[4], "Two approvals, parallel tasks, series tasks, shared data"),
    }.items())

pages = [f'''<section class="page" id="start"><h1>Learn ServiceNow Request Management by building it</h1>
<p class="lead">Four use cases, from a first catalog item to a multi-team onboarding request. Do them in order, because each one reuses records from the one before.</p>
<nav class="rows" aria-label="Use cases">{cards}</nav>
<h2>How to work through it</h2>
<p>Each use case has a <strong>brief</strong> and <strong>build steps</strong>. Try to build it from the brief first. Open the build steps when you are stuck, or to compare afterwards. It is finished when every acceptance test in the brief passes.</p>
<p>Tick <strong>Done</strong> on each step as you go. Your ticks are saved in this browser only.</p>
{render(web(start).replace("All scripts in this guide assume it", "All scripts here assume it"), "start")}</section>''']
for i, (t, lv) in UC.items():
    head = f'<p class="level">Use case {i} · {lv}</p><h1>{t}</h1>'

    def tabs(cur):
        a, b = (' aria-current="page"', "") if cur == "b" else ("", ' aria-current="page"')
        return f'<nav class="tabs" aria-label="{t}"><a href="#uc{i}"{a}>Brief</a><a href="#uc{i}-build"{b}>Build steps</a></nav>'

    nxt = (f'<a href="#uc{i + 1}">Next: {UC[i + 1][0]}</a>' if i < 4 else '<a href="#coverage">See the topics you covered</a>')
    pages.append(f'<section class="page" id="uc{i}">{head}{tabs("b")}{render(brief[i], f"b{i}")}'
                 f'<p class="next"><a href="#uc{i}-build">Open the build steps</a></p></section>')
    body = render(web(build[i]).replace("#BRIEF", f"#uc{i}"), f"uc{i}")
    pages.append(f'<section class="page" id="uc{i}-build">{head}{tabs("s")}{body}<p class="next">{nxt}</p></section>')
pages.append(f'<section class="page" id="coverage"><h1>Topics covered</h1>{render(coverage, "cov")}</section>')
pages.append(f'<section class="page" id="fix"><h1>Fix common problems</h1>{render(fix, "fix")}</section>')

nav = '<a href="#start">Start here</a>' + "".join(
    f'<a href="#uc{i}" data-uc="uc{i}"><span>{i}. {t}</span><small data-count="uc{i}"></small></a>' for i, (t, _) in UC.items()
) + '<a href="#coverage">Topics covered</a><a href="#fix">Fix problems</a>'

out = (ROOT / "tools" / "template.html").read_text(encoding="utf-8").replace("{{NAV}}", nav).replace("{{PAGES}}", "\n".join(pages))
assert ".md)" not in out and "{{" not in out.split("<script>")[0]
(ROOT / "index.html").write_text(out, encoding="utf-8")
print("index.html", len(out))
