#!/usr/bin/env python3
"""Turn report.json into a designed, self-contained web page.

    python3 build_report.py report.json report.html

The AI writes the words and facts in report.json (docs/REPORT.md explains every part).
This file owns the design, so every report looks finished and every link works.
It runs check_report.py first and refuses to build a report that fails. Add --draft to
build anyway: the page is then marked DRAFT at the top.

Python 3.8 or later, no other packages. It never goes online.
"""
import base64
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_report as rules  # noqa: E402

STATUS = {"working": "good", "strong": "good", "in motion": "info", "solid": "info",
          "open lane": "open", "not yet built": "open", "gap": "gap", "unknown": "none",
          "not relevant": "none"}
MARK = {"good": "\u2713", "info": "\u2192", "open": "+", "gap": "!", "none": "?"}
PHASES = rules.PHASES

CSS = """
:root{--ink:#17202b;--mut:#566070;--line:#dfe3e8;--soft:#f5f6f8;--paper:#fff;--deep:#12263f;--accent:#a4501c;
--good:#1f6b41;--goodb:#e6f3eb;--info:#25508f;--infob:#e8eefa;--open:#875009;--openb:#fbf0dc;--gap:#a32a2a;--gapb:#fbe9e8;--none:#4f5866;--noneb:#eceef1;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:16.5px/1.62 var(--sans)}
.w{max-width:1080px;margin:0 auto;padding:0 28px}a{color:var(--info)}p{margin:0 0 14px;max-width:70ch}
h1,h2,h3{font-family:var(--serif);font-weight:600;line-height:1.18;letter-spacing:-.01em;margin:0}
.cover{background:var(--deep);color:#fff;padding:64px 0 58px}.cover .kick{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:#c9d5e4}
.cover h1{font-size:clamp(34px,5.4vw,58px);margin:18px 0 14px;max-width:24ch}.cover .sub{font-size:19px;color:#dbe4ef;max-width:62ch}
.cover dl{display:flex;flex-wrap:wrap;gap:14px 44px;margin:38px 0 0}.cover dt{font-size:12.5px;color:#b9c7d9}.cover dd{margin:2px 0 0;font-size:15.5px}
.draft{background:#7d1f1f;color:#fff;padding:10px 0;font-weight:600}
nav.top{position:sticky;top:0;z-index:9;background:rgba(255,255,255,.97);border-bottom:1px solid var(--line)}
nav.top .w{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none}nav.top a{flex:none;padding:14px 12px;font-size:14.5px;color:var(--ink);text-decoration:none;border-bottom:2px solid transparent}
nav.top a:hover,nav.top a.on{border-color:var(--accent);color:var(--accent)}
section{padding:62px 0 0;scroll-margin-top:44px}tr[id]{scroll-margin-top:64px}section h2{font-size:clamp(27px,3.4vw,38px);margin-bottom:16px}
.lead{font-family:var(--serif);font-size:clamp(20px,2.4vw,25px);line-height:1.42;max-width:46ch;margin-bottom:22px}
h3{font-size:22px;margin:0 0 8px}h4{font-size:15px;margin:0 0 6px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:0;border-top:2px solid var(--deep);border-bottom:1px solid var(--line);margin:28px 0}
.facts div{padding:18px 20px 18px 0}.facts b{display:block;font:600 33px/1.1 var(--serif);color:var(--deep);margin-bottom:6px}.facts span{font-size:14.5px;color:var(--mut)}
.prio{counter-reset:p;list-style:none;margin:22px 0;padding:0}.prio li{counter-increment:p;display:grid;grid-template-columns:46px 1fr;padding:15px 0;border-top:1px solid var(--line)}
.prio li:before{content:counter(p);font:600 27px/1.1 var(--serif);color:var(--accent)}.prio a{font-weight:650;color:var(--ink);text-decoration-color:var(--accent);text-underline-offset:3px}.prio small{display:block;font-size:15px;color:var(--mut)}
.toc{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:0 28px;margin:14px 0 0;padding:0;list-style:none}.toc a{display:block;padding:9px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}.toc a:hover{color:var(--accent)}
.cred{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:22px 40px}.cred div{border-top:2px solid var(--good);padding-top:12px}.cred p{margin:0;color:var(--mut)}
.scroll{overflow-x:auto;margin:18px 0 26px}table{width:100%;border-collapse:collapse;font-size:15px;min-width:560px}caption{text-align:left;font-weight:650;padding-bottom:9px}
th{text-align:left;font-size:13px;color:var(--mut);font-weight:600;border-bottom:2px solid var(--deep);padding:9px 14px 9px 0;vertical-align:bottom}td{border-bottom:1px solid var(--line);padding:11px 14px 11px 0;vertical-align:top}
tr.grp td{background:var(--soft);font-weight:650;padding-left:10px}tr.us td{background:#fdf4ee;font-weight:600}
.st{display:inline-block;white-space:nowrap;font-size:13px;font-weight:650;padding:2px 9px 2px 7px;border-radius:4px}.st i{font-style:normal;margin-right:5px}
.good{color:var(--good);background:var(--goodb)}.info{color:var(--info);background:var(--infob)}.open{color:var(--open);background:var(--openb)}.gap{color:var(--gap);background:var(--gapb)}.none{color:var(--none);background:var(--noneb)}
.sec{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-bottom:14px}.sec h2{margin:0}section.ch{border-top:1px solid var(--line);margin-top:58px;padding-top:44px}section.ch>.w>h2{font-size:32px}
.f{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:8px 52px;padding:26px 0;border-top:1px solid var(--line);scroll-margin-top:56px}.side{font-size:15px}.side b,.a .links b{display:block;font-size:13px;color:var(--mut);font-weight:600}
.links{font-size:15px;margin:0 0 8px}.onlyprint{display:none}.w>.ev{margin-bottom:26px}.ref{font-size:12px;color:var(--mut);margin-left:3px}details{font-size:14.5px;color:var(--mut);margin-top:6px}summary{cursor:pointer;color:var(--info);padding:5px 0}details p,details li{font-size:14.5px;margin:0 0 7px;max-width:82ch}details ul{padding-left:19px;margin:6px 0}
.chart{margin:26px 0;max-width:760px}.chart .t{font-weight:650;margin-bottom:12px}.bar{display:grid;grid-template-columns:minmax(110px,190px) 1fr;gap:14px;align-items:center;font-size:14.5px;margin:7px 0}.bar .k{text-align:right;overflow-wrap:anywhere}
.bar .tr{display:flex;align-items:center;gap:8px}.bar .b{height:17px;min-width:2px;border-radius:0 4px 4px 0;background:#8b9bb0}.bar.us .b{background:var(--accent)}.bar.us .k{font-weight:650}.chart .n{font-size:13.5px;color:var(--mut);margin-top:10px}
.shots{display:flex;flex-wrap:wrap;gap:26px;margin:24px 0}figure{margin:0;max-width:100%}figure img{display:block;max-width:100%;max-height:520px;border:1px solid var(--line);border-radius:6px}figcaption{font-size:13.5px;color:var(--mut);margin-top:7px;max-width:52ch}
.plan{background:var(--soft);margin-top:62px;padding-bottom:52px}.phase{margin:36px 0 0}.phase>h3{font-size:26px;padding-bottom:10px;border-bottom:2px solid var(--deep)}
.road{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:26px 32px;margin:28px 0 10px}.road h3{font-size:19px;border-top:3px solid var(--accent);padding-top:10px}.road ul{list-style:none;margin:0;padding:0;font-size:14.5px;line-height:1.4}.road li{padding:6px 0}.road a{color:var(--ink);text-decoration:none}.road a:hover{text-decoration:underline}
.tools button{font:600 14.5px var(--sans);padding:10px 16px;border:1px solid var(--deep);border-radius:6px;background:#fff;color:var(--deep);cursor:pointer}
.a{background:#fff;border:1px solid var(--line);border-radius:8px;margin:10px 0;scroll-margin-top:60px;font-size:inherit;color:var(--ink)}.a>summary{display:grid;grid-template-columns:44px 1fr 20px;align-items:start;padding:18px 22px;color:var(--ink);list-style:none}.a>summary::-webkit-details-marker{display:none}
.a>summary:after{content:"+";font:400 26px/1 var(--sans);color:var(--accent);text-align:right}.a[open]>summary:after{content:"\\2212"}.a .num{font:600 24px/1.15 var(--serif);color:var(--accent)}.a .ti{display:block;font:600 20px/1.3 var(--serif)}.a .wy{display:block;color:var(--mut);font-size:15.5px;margin-top:3px;max-width:74ch}
.a .body{padding:0 22px 18px 66px}.a .body p,.a .body li{font-size:16px}.a .body .care,.a .body .links{font-size:15px}
.meta{display:flex;flex-wrap:wrap;gap:3px 24px;font-size:14px;margin:9px 0 0;color:var(--mut)}.meta b{color:var(--ink)}.a ol{margin:8px 0 12px;padding-left:21px}.a li{margin-bottom:4px;max-width:72ch}
.copy{border-left:3px solid var(--accent);padding:4px 0 4px 16px;margin:12px 0;white-space:pre-line;max-width:70ch}.copy small,.care b{display:block;font-size:13px;color:var(--mut)}.care{font-size:15px;background:var(--openb);padding:10px 14px;border-radius:6px;max-width:74ch}
.src td{font-size:13.5px;overflow-wrap:anywhere}footer{margin-top:60px;padding:26px 0 44px;border-top:1px solid var(--line);font-size:13.5px;color:var(--mut)}
:focus-visible{outline:3px solid var(--info);outline-offset:2px}:target{animation:hi 1.8s}@keyframes hi{from{background-color:#fbe6d8}}
@media screen and (max-width:600px){.w{padding:0 18px}nav.top:after{content:"";position:absolute;right:0;top:0;bottom:1px;width:44px;background:linear-gradient(90deg,rgba(255,255,255,0),#fff);pointer-events:none}.cover{padding:42px 0 38px}section{padding-top:46px}.bar{grid-template-columns:96px 1fr}.f{grid-template-columns:1fr}.a>summary{grid-template-columns:34px 1fr 18px;padding:16px 14px}.a .body{padding:0 14px 14px}
.scroll{overflow:visible}table{min-width:0}table,caption,tbody,tr,td{display:block;width:auto}thead{display:none}tr{padding:12px 0;border-bottom:1px solid var(--line)}td{border:0;padding:2px 0;overflow-wrap:anywhere}td[data-l]:before{content:attr(data-l);display:block;font-size:12.5px;font-weight:600;color:var(--mut)}td:first-child{font-weight:650}td:first-child:before{display:none!important}tr.grp{padding:0;border:0}tr.grp td{padding:8px 10px}tr.us{background:#fdf4ee;padding:12px 10px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}:target{animation:none}}
@media print{@page{margin:13mm}body{font-size:9pt;line-height:1.4}.w{max-width:none!important;padding:0!important}.cover .w{padding:0 9mm!important}nav.top,.toc,.tools,.ev,.all,.ref,.noprint{display:none!important}.onlyprint{display:block!important}h1{font-size:28pt!important}section h2,section.ch>.w>h2{font-size:17pt!important;margin-bottom:7px}h3{font-size:12pt!important}.a .ti{font-size:11.5pt}.a .body p,.a .body li,.side,.links,.a .wy,td,th{font-size:8.8pt!important}td,th{padding:5px 8px 5px 0!important}.shots{flex-wrap:nowrap;gap:14px}.shots figure{flex:1 1 0;min-width:0}figure img{max-height:85mm}.f{padding:11px 0}.a{margin:6px 0}.a>summary{padding:9px 12px}.a .body{padding:0 12px 8px 56px}.road,.facts{grid-template-columns:repeat(4,1fr)!important;gap:14px}.ch .w>h2+p,.lead{break-after:avoid}.cover,.st,.bar .b,.facts,tr.us td,.care{-webkit-print-color-adjust:exact;print-color-adjust:exact}
section{padding:16px 0 4px!important}.f,.bar,tr,figure,.a>summary{break-inside:avoid}.a>summary:after{content:""!important}.src{font-size:8pt}h2,h3,h4{break-after:avoid}.scroll{overflow:visible}table{min-width:0}a{color:inherit}.plan{background:none}}
"""

JS = """
(function(){var l=[].slice.call(document.querySelectorAll('nav.top a')),s=l.map(function(a){return document.getElementById(a.hash.slice(1))});
function m(){var k=0;s.forEach(function(e,i){if(e&&e.getBoundingClientRect().top<130)k=i});l.forEach(function(a,i){a.classList.toggle('on',i===k)})}
addEventListener('scroll',m,{passive:true});m();
function each(q,v){document.querySelectorAll(q).forEach(function(d){d.open=v})}var b=document.getElementById('all'),o=false;
b.addEventListener('click',function(){o=!o;each('details.a',o);b.textContent=o?'Close every action':'Open every action'});
addEventListener('beforeprint',function(){each('details.a,details.all',true)})})();
"""


def esc(value):
    return html.escape(str(value if value is not None else ""), quote=True)


def nice(date):
    """2026-12-29 becomes December 29, 2026."""
    when = rules.day(date)
    return f"{when:%B} {when.day}, {when.year}" if when else str(date or "")


def link(url, text=None):
    """Only web links become links; anything else is shown as plain text."""
    url = str(url or "")
    if re.match(r"https?://[^\s\"'<>]+$", url):
        return f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(text or url)}</a>'
    return esc(text or url)


def badge(word):
    kind = STATUS.get(str(word).lower(), "none")
    mark = "\u2013" if str(word).lower() == "not relevant" else MARK[kind]
    return f'<span class="st {kind}"><i aria-hidden="true">{mark}</i>{esc(word)}</span>'


def grid(columns, rows, caption="", cls=""):
    # On a phone each row becomes a card, so every cell carries its column's name.
    def label(html_row):
        names = iter(columns)
        return re.sub(r"<td>", lambda _: f'<td data-l="{esc(next(names, ""))}">', html_row)
    rows = [label(r) for r in rows]
    head = "".join(f'<th scope="col">{esc(c)}</th>' for c in columns)
    cap = f"<caption>{esc(caption)}</caption>" if caption else ""
    return f'<div class="scroll"><table class="{cls}">{cap}<thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def row(cells, cls=""):
    return f'<tr class="{cls}">' + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"


class Page:
    def __init__(self, data, folder):
        self.d, self.folder = data, pathlib.Path(folder).resolve()
        self.src = {s["id"]: s for s in data.get("sources", [])}
        self.act = {a["id"]: a for a in data.get("actions", [])}
        self.found = {f["id"]: f["title"] for s in data["sections"] for f in s.get("findings", [])}
        order = [a for key in PHASES for a in data.get("actions", []) if str(a.get("phase")) == key]
        self.number = {a["id"]: n for n, a in enumerate(order, 1)}      # numbered as the reader meets them
        self.titles = {s["id"]: s["title"] for s in data["sections"]}

    def evidence(self, item):
        """The click-to-open box: where it came from and how to check it."""
        out = []
        for label, key in (("How we know", "how"), ("How sure", "sure"), ("It would be wrong if", "wrong_if")):
            if item.get(key):
                out.append(f"<p><b>{label}:</b> {esc(item[key])}</p>")
        gone = item.get("absence")
        if gone:
            text = f"{gone.get('searched', '')} Confidence: {gone.get('confidence', '')}."
            out.append(f"<p><b>How we looked:</b> {esc(text)} {esc(gone.get('normal', ''))}</p>")
        points = []
        for ref in item.get("e", []):
            s = self.src.get(ref)
            if s:
                points.append(f'<li>{link(s.get("url"), s.get("name"))}, {esc(s.get("date"))}. {esc(s.get("showed"))} '
                              f'<a href="#{esc(ref)}">[{esc(ref)}]</a></li>')
        if points:
            out.append("<ul>" + "".join(points) + "</ul>")
        return f'<details class="ev"><summary>Evidence</summary>{"".join(out)}</details>' if out else ""

    def picture(self, image):
        path = (self.folder / str(image.get("file", ""))).resolve()
        kinds = {".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp"}
        if self.folder not in path.parents or path.suffix.lower() not in kinds or not path.is_file():
            raise ValueError(f"picture not found beside report.json: {image.get('file')}")
        body = base64.b64encode(path.read_bytes()).decode("ascii")
        return (f'<figure><img alt="{esc(image.get("alt"))}" src="data:image/{kinds[path.suffix.lower()]};base64,{body}">'
                f'<figcaption>{esc(image.get("caption"))}</figcaption></figure>')

    def chart(self, c):
        top = max([float(i["value"]) for i in c["items"]] + [0]) or 1
        bars = ""
        for i in c["items"]:
            shown = i.get("shown") or f'{i["value"]:,}'
            tip = f'{i["label"]}: {shown} {c.get("unit", "")}'.strip()
            bars += (f'<div class="bar{" us" if i.get("us") else ""}" title="{esc(tip)}"><span class="k">{esc(i["label"])}</span>'
                     f'<span class="tr"><span class="b" style="width:{max(0.0, float(i["value"])) / top * 82:.1f}%"></span><span>{esc(shown)}</span></span></div>')
        return (f'<div class="chart"><div class="t">{esc(c["title"])}</div>{bars}<p class="n">{esc(c.get("note"))}</p>{self.evidence(c)}</div>')

    def table(self, t):
        rows = [row([badge(c) if str(c).lower() in STATUS else esc(c) for c in r],
                    "us" if n == t.get("us_row") else "") for n, r in enumerate(t["rows"])]
        note = f'<p class="n">{esc(t["note"])}</p>' if t.get("note") else ""
        return grid(t["columns"], rows, t.get("title", "")) + note + self.evidence(t)

    def finding(self, f):
        jump = ", ".join(f'<a href="#{esc(a)}">{esc(self.act[a]["title"])}</a>' for a in f.get("actions", []) if a in self.act)
        jump = f'<p class="links"><b>What to do</b> {jump}</p>' if jump else (
            f'<p class="links">{esc(f["no_action"])}</p>' if f.get("no_action") else "")
        so = f'<p class="so"><b>Why it matters</b> {esc(f["matters"])}</p>' if f.get("matters") else ""
        return (f'<div class="f" id="{esc(f["id"])}"><div><h3>{esc(f["title"])}</h3><p>{esc(f["text"])}</p>{self.evidence(f)}</div>'
                f'<div class="side">{so}{jump}</div></div>')

    def section(self, s):
        verdict = next((x["verdict"] for x in self.d.get("scorecard", []) if x.get("section") == s["id"]), None)
        out = f'<section class="ch" id="{esc(s["id"])}"><div class="w"><div class="sec"><h2>{esc(s["title"])}</h2>{badge(verdict) if verdict else ""}</div>'
        if s.get("skipped"):
            return out + f'<p>Left out: {esc(s["skipped"])}</p></div></section>'
        out += f'<p class="lead">{esc(s["intro"])}</p>'
        if s.get("images"):
            out += '<div class="shots">' + "".join(self.picture(i) for i in s["images"]) + "</div>"
        out += "".join(self.chart(c) for c in s.get("charts", []))
        out += "".join(self.table(t) for t in s.get("tables", []))
        return out + "".join(self.finding(f) for f in s.get("findings", [])) + "</div></section>"

    def action(self, a):
        meta = "".join(f"<span>{label}: <b>{esc(a.get(key))}</b></span>" for label, key in
                       (("Who", "owner"), ("Effort", "effort"), ("Cost", "cost"), ("Impact", "impact")))
        why = ", ".join(f'<a href="#{esc(f)}">{esc(self.found[f])}</a>' for f in a.get("findings", []) if f in self.found)
        why = why or f'<a href="#{esc(a.get("section"))}">{esc(self.titles.get(a.get("section")))}</a>'
        steps = "".join(f"<li>{esc(s)}</li>" for s in a.get("steps", []))
        copy = f'<div class="copy"><small>Words you can use</small>{esc(a["copy"])}</div>' if a.get("copy") else ""
        care = f'<p class="care"><b>Before you start</b>{esc(a["caution"])}</p>' if a.get("caution") else ""
        return (f'<details class="a" id="{esc(a["id"])}"><summary><span class="num">{self.number.get(a["id"], "")}</span><span class="head"><span class="ti">{esc(a["title"])}</span>'
                f'<span class="wy">{esc(a["why"])}</span><span class="meta">{meta}</span></span></summary><div class="body">{care}<ol>{steps}</ol>{copy}'
                f'<p><b>How you\'ll know:</b> {esc(a["measure"])}</p><p class="links">Based on: {why}</p></div></details>')

    def refs(self, item):
        """Small links to the source rows, for tables where a box on every line would be noise."""
        if item.get("absence"):
            return self.evidence(item)
        return "".join(f' <a class="ref" href="#{esc(r)}">{esc(r)}</a>' for r in item.get("e", []))

    def build(self, draft=False):
        d, b, p = self.d, self.d["business"], self.d["prepared"]
        top = [("summary", "Summary"), ("working", "What's working"), ("scorecard", "Scorecard"), ("channels", "Channels"),
               ("detail", "Findings"), ("plan", "Growth plan"), ("unknowns", "Open questions"), ("method", "Method")]
        nav = "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in top)
        out = ['<!doctype html><html lang="' + esc(p.get("lang", "en")) + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
               '<meta name="robots" content="noindex"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'; script-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">'
               f'<title>{esc(b["name"])}: {esc(p["title"])}</title><style>{CSS}</style></head><body>']
        if draft:
            out.append('<div class="draft"><div class="w">DRAFT. This report hasn\'t passed its checks yet.</div></div>')
        out.append(f'<header class="cover"><div class="w"><div class="kick">{esc(p["title"])}</div><h1>{esc(b["name"])}</h1><p class="sub">{esc(b["what"])}</p><dl>'
                   + "".join(f"<div><dt>{k}</dt><dd>{esc(v)}</dd></div>" for k, v in
                             (("Prepared for", p.get("for")), ("Prepared by", p.get("by")), ("Researched", nice(p.get("date"))), ("Website", b.get("url"))) if v)
                   + f'</dl></div></header><nav class="top" aria-label="Report"><div class="w">{nav}</div></nav><main>')

        s = d["summary"]
        out.append(f'<section id="summary"><div class="w"><h2>Summary</h2><p class="lead">{esc(s["headline"])}</p>'
                   + "".join(f"<p>{esc(t)}</p>" for t in s["paragraphs"]))
        if s.get("facts"):
            out.append('<div class="facts">' + "".join(f'<div><b>{esc(f["value"])}</b><span>{esc(f["label"])}</span></div>' for f in s["facts"]) + "</div>")
        out.append("<h3>Do these first</h3><ol class='prio'>" + "".join(
            f'<li><div><a href="#{esc(i)}">{esc(self.act[i]["title"])}</a><small>{esc(self.act[i]["why"])}</small></div></li>'
            for i in s["priorities"] if i in self.act) + "</ol><h3 class='noprint'>In this report</h3><ul class='toc'>"
            + "".join(f'<li><a href="#{esc(i)}">{esc(t)}</a></li>' for i, t in
                      top[1:4] + [(x["id"], x["title"]) for x in d["sections"]] + top[5:]) + "</ul></div></section>")

        out.append('<section id="working"><div class="w"><h2>What\'s already working</h2><p>Protect these. They\'re easy to break by accident in a redesign.</p><div class="cred">'
                   + "".join(f'<div><h4>{esc(x["title"])}</h4><p>{esc(x["text"])}</p>{self.evidence(x)}</div>' for x in d["working"]) + "</div></div></section>")
        out.append('<section id="scorecard"><div class="w"><h2>Scorecard</h2><p>Verdicts, not marks. <b>Not yet built</b> means it hasn\'t been started, which can be normal. <b>Gap</b> means it needs fixing.</p>'
                   + grid(("Theme", "Verdict", "Why"), [row((f'<a href="#{esc(x["section"])}">{esc(x["theme"])}</a>', badge(x["verdict"]), esc(x["basis"]))) for x in d["scorecard"]]) + "</div></section>")
        rows, last = [], None
        for c in d["channels"]:
            if c["group"] != last:
                last = c["group"]
                rows.append(f'<tr class="grp"><td colspan="3">{esc(last)}</td></tr>')
            more = f' <a href="#{esc(c["discovery"])}">What would answer it</a>' if c.get("discovery") else ""
            rows.append(row((esc(c["name"]), badge(c["status"]), esc(c["what"]) + more + self.refs(c))))
        out.append('<section id="channels"><div class="w"><h2>Channel map</h2><p>Every way a customer could find or hear from this business. An <b>open lane</b> is one nobody has started yet.</p>'
                   + grid(("Channel", "Status", "What we saw"), rows) + "</div></section><div id='detail'></div>")
        out += [self.section(x) for x in d["sections"]]

        out.append('<section class="plan" id="plan"><div class="w"><h2>Growth plan</h2><p>' + esc(d["plan_intro"]) + "</p>")
        out.append('<div class="road">' + "".join(f'<div><h3>{title}</h3><ul>' + "".join(
            f'<li><a href="#{esc(a["id"])}">{esc(a["title"])}</a></li>' for a in d["actions"] if str(a["phase"]) == key) + "</ul></div>"
            for key, title in PHASES.items()) + '</div><p class="tools"><button type="button" id="all">Open every action</button></p>')
        for key, title in PHASES.items():
            group = [a for a in d["actions"] if str(a["phase"]) == key]
            if group:
                out.append(f'<div class="phase" id="phase-{key}"><h3>{title}</h3>' + "".join(self.action(a) for a in group) + "</div>")
        out.append("</div></section>")

        out.append('<section id="unknowns"><div class="w"><h2>Open questions</h2><p>What couldn\'t be seen from outside, and how to settle each one.</p>'
                   + grid(("Question", "Who can answer", "How", "What it would change"),
                          [f'<tr id="{esc(q["id"])}">' + "".join(f"<td>{esc(q[k])}</td>" for k in ("question", "who", "how", "changes")) + "</tr>" for q in d["discovery"]]))
        if d.get("agreed"):
            out.append(grid(("What", "Agreed", "Confirmed?"), [row((esc(x["what"]), esc(x["answer"]), esc(x["confirmed"]))) for x in d["agreed"]], "What we agreed before writing"))
        m = d["method"]
        out.append('</div></section><section id="method"><div class="w"><h2>Method and limits</h2>' + "".join(f"<p>{esc(t)}</p>" for t in m["paragraphs"]))
        if m.get("refused"):
            out.append(grid(("Source", "What happened", "What would settle it"), [row((esc(x["source"]), esc(x["what"]), esc(x["settle"]))) for x in m["refused"]], "Sources that weren't available to us"))
        if m.get("too_new"):
            out.append("<p><b>Not counted against the business, because it's too new to have them:</b> " + esc(", ".join(m["too_new"])) + ".</p>")
        out.append('<p class="onlyprint">Every fact in this report has a source. The list, and the evidence behind each finding, are in the web version.</p><details class="all"><summary>Every source</summary>' + grid(("ID", "How we know", "Source", "Date", "What was counted", "What it showed"), [
            f'<tr id="{esc(x["id"])}">' + "".join(f"<td>{c}</td>" for c in (esc(x["id"]), esc(x["kind"]), link(x.get("url"), x["name"]), esc(x["date"]), esc(x["counted"]), esc(x["showed"]))) + "</tr>"
            for x in d["sources"]], cls="src") + "</details></div></section></main>")
        credit = "" if p.get("hide_credit") else " Made with the AI Marketing Report Guide."
        # A link to a row inside a closed box has to open the box first.
        opener = "addEventListener('hashchange',o);document.addEventListener('click',function(v){var a=v.target.closest&&v.target.closest('a[href^=\"#\"]');if(a&&a.hash===location.hash)setTimeout(o,0)});function o(){var e=document.getElementById(location.hash.slice(1)),x=e&&e.closest('details');if(x&&!x.open){x.open=true;e.scrollIntoView()}}o();"
        out.append(f'<footer><div class="w">{esc(b["name"])}. Researched {esc(nice(p["date"]))} from public sources with AI help. Not legal, tax or financial advice.{credit} <a href="#summary">Back to the summary</a></div></footer><script>{JS}{opener}</script></body></html>')
        return "\n".join(out)


def dead_links(page):
    ids = re.findall(r'\bid=["\']([^"\']+)', page)
    twice = sorted({i for i in ids if ids.count(i) > 1})
    dead = sorted(set(re.findall(r'href=["\']#([^"\']+)', page)) - set(ids))
    return [f"link goes nowhere: #{i}" for i in dead] + [f"id used twice: {i}" for i in twice]


def main(argv):
    args = [a for a in argv[1:] if a != "--draft"]
    draft = "--draft" in argv
    if len(args) != 2:
        print(__doc__)
        return 2
    source = pathlib.Path(args[0])
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"Couldn't read the report: {error}")
        return 2
    problems = rules.check(data)
    if problems and not draft:
        rules.show(problems)
        return 1
    try:
        page = Page(data, source.parent).build(draft=bool(problems))
    except (KeyError, TypeError, ValueError, AttributeError) as error:
        print(f"Couldn't build the page: {type(error).__name__}: {error}")
        return 1
    dead = dead_links(page)
    if dead:
        rules.show(dead)
        return 1
    pathlib.Path(args[1]).write_text(page, encoding="utf-8")
    print(f"Built {args[1]}" + (f" as a DRAFT with {len(problems)} problem(s) left" if problems else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
