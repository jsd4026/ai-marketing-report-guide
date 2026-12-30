#!/usr/bin/env python3
"""Join the guide into ALL_IN_ONE.md, for chat tools that can't open links.

Run it after any change. With --check it only says whether the file is current.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["AGENTS.md", "docs/FIRST_REPLY.md", "docs/CHANNELS.md", "docs/CHECKS.md",
         "docs/BUSINESS_TYPES.md", "docs/REGULATED.md", "docs/REPORT.md", "docs/QUALITY.md", "templates/page_shell.html",
         "examples/local-plumber.md", "docs/SOURCES.md"]
HEAD = """# AI Marketing Report Guide: all in one file

For chat tools that can't open links. AI: the whole guide is here, so there's nothing
to fetch in step 0, but do try your tools as it says. Check that you can read this
file's last line, END OF FILE: ALL_IN_ONE.md. If you can't, read it in parts.
Start at AGENTS.md below. Links between files point to parts of this file.
"""


SHELL = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>[Business]: Marketing audit and growth plan</title><style>%s</style></head><body>
<!-- Replace everything in [brackets]. Repeat the blocks marked REPEAT. Every id is used once, and every #link needs a matching id. -->
<header class="cover"><div class="w"><div class="kick">Marketing audit and growth plan</div><h1>[Business]</h1><p class="sub">[What it does, and where]</p>
<dl><div><dt>Prepared for</dt><dd>[Name]</dd></div><div><dt>Researched</dt><dd>[Date]</dd></div><div><dt>Website</dt><dd>[Address]</dd></div></dl></div></header>
<nav class="top" aria-label="Report"><div class="w"><a href="#summary">Summary</a><a href="#working">What's working</a><a href="#scorecard">Scorecard</a><a href="#channels">Channels</a><a href="#detail">Findings</a><a href="#plan">Growth plan</a><a href="#unknowns">Open questions</a><a href="#method">Method</a></div></nav>
<main>
<section id="summary"><div class="w"><h2>Summary</h2><p class="lead">[The situation in one sentence]</p><p>[Two or three short paragraphs]</p>
<div class="facts"><!-- REPEAT 3 or 4 --><div><b>[Number]</b><span>[What it counts]</span></div></div>
<h3>Do these first</h3><ol class="prio"><!-- REPEAT 3 to 5 --><li><div><a href="#A1">[Action]</a><small>[Why]</small></div></li></ol>
<h3>In this report</h3><ul class="toc"><li><a href="#brand">Brand and trust</a></li>[[TOC]]</ul></div></section>
<section id="agreed"><div class="w"><h2>What this report assumes</h2><div class="scroll"><table><thead><tr><th>What</th><th>Agreed</th><th>Confirmed?</th></tr></thead><tbody><!-- REPEAT --><tr><td data-l="What">[What]</td><td data-l="Agreed">[Answer]</td><td data-l="Confirmed?">[Yes, or No, we used our own guess]</td></tr></tbody></table></div></div></section>
<section id="working"><div class="w"><h2>What's already working</h2><div class="cred"><!-- REPEAT --><div><h4>[Title]</h4><p>[Detail]</p></div></div></div></section>
<section id="scorecard"><div class="w"><h2>Scorecard</h2><div class="scroll"><table><thead><tr><th>Theme</th><th>Verdict</th><th>Why</th></tr></thead><tbody>
<!-- REPEAT. Labels: "st good" Strong or Working, "st info" Solid or In motion, "st open" Not yet built or Open lane, "st gap" Gap, "st none" Unknown or Not relevant -->
<tr><td data-l="Theme"><a href="#brand">Brand and trust</a></td><td data-l="Verdict"><span class="st gap"><i>!</i>Gap</span></td><td data-l="Why">[Why]</td></tr></tbody></table></div></div></section>
<section id="channels"><div class="w"><h2>Channels</h2><div class="scroll"><table><thead><tr><th>Channel</th><th>Status</th><th>What we saw</th></tr></thead><tbody>
<!-- REPEAT --><tr class="grp"><td colspan="3">Brand and trust</td></tr><tr><td data-l="Channel">[Channel]</td><td data-l="Status"><span class="st none"><i>?</i>Unknown</span></td><td data-l="What we saw">[Detail] <a href="#D1">What would answer it</a></td></tr></tbody></table></div></div></section>
<div id="detail"></div>
<!-- All eleven sections are here. Keep every one. Copy the chart, finding and table blocks from the first into the others -->
<section class="ch" id="brand"><div class="w"><div class="sec"><h2>Brand and trust</h2><span class="st gap"><i>!</i>Gap</span></div><p class="lead">[Your judgment in one or two sentences]</p>
<!-- This section needs a table: who to win, what sets them looking, what worries them, what to say -->
<div class="chart"><div class="t">[A real comparison of three or more]</div><!-- REPEAT. The width is the share of the largest --><div class="bar"><span class="k">[Name]</span><span class="tr"><span class="b" style="width:70%%"></span>[Number]</span></div><div class="n">[What the bars show, and what they don't]</div></div>
<!-- REPEAT for each finding --><div class="f"><div><h3>[What you saw]</h3><p>[Detail]</p><details><summary>Evidence</summary><p>[Seen, Search or Told: source link, date, what was counted. How sure]</p></details></div><div class="side"><b>Why it matters</b><p>[Why]</p><b>What to do</b><p><a href="#A1">[Action]</a></p></div></div>
</div></section>
[[OTHERS]]
<section class="plan" id="plan"><div class="w"><h2>Growth plan</h2><p>[How the plan is ordered]</p>
<!-- REPEAT for each stage --><div class="phase"><h3>First 30 days</h3>
<!-- REPEAT for each action --><details class="a" id="A1"><summary><span class="num">1</span><span><span class="ti">[Action]</span><span class="wy">[Why]</span></span></summary><div class="body"><div class="meta"><span><b>Who</b> [Owner]</span><span><b>Effort</b> [Low]</span><span><b>Cost</b> [Free]</span></div><ol><li>[Step]</li></ol><div class="copy"><small>Words you can use</small>[Text]</div><p><b>How you'll know:</b> [Measure]</p><div class="care"><b>Before you start</b>[Condition, if any]</div></div></details></div></div></section>
<section id="unknowns"><div class="w"><h2>Open questions</h2><div class="scroll"><table><thead><tr><th>Question</th><th>Who can answer</th><th>How</th><th>What it would change</th></tr></thead><tbody><!-- REPEAT --><tr id="D1"><td data-l="Question">[Question]</td><td data-l="Who can answer">[Who]</td><td data-l="How">[How]</td><td data-l="What it would change">[Change]</td></tr></tbody></table></div></div></section>
<section id="method"><div class="w"><h2>Method and limits</h2><p>[How it was done, what refused, who checked it]</p><details><summary>All sources</summary><div class="scroll"><table class="src"><thead><tr><th>Source</th><th>Date</th><th>What was counted</th><th>What it showed</th></tr></thead><tbody><!-- REPEAT --><tr><td data-l="Source"><a href="[address]">[Name]</a></td><td data-l="Date">[Date]</td><td data-l="What was counted">[Count]</td><td data-l="What it showed">[Shown]</td></tr></tbody></table></div></details></div></section>
</main><footer><div class="w">Made with the AI Marketing Report Guide.</div></footer>
<script>function go(){var e=document.getElementById(location.hash.slice(1));if(e&&e.tagName=='DETAILS')e.open=true}addEventListener('hashchange',go);document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(a)setTimeout(go,0)});go()</script>
</body></html>
"""


OTHERS = {"website": "Website and inquiries", "seo": "Search engines (SEO)", "local": "Local search", "ai": "AI search",
          "ads": "Ads", "social": "Social and video", "reviews": "Reviews", "partners": "Referrals, partners and email",
          "competitors": "Competitors and market", "tracking": "Tracking"}
TABLES = {"seo": "each phrase, and who shows up", "ai": "each question, and who was named", "ads": "each business, and what its ads say",
          "competitors": "the same checks for everyone", "tracking": "the numbers to watch, and today's figure"}


def others():
    out = []
    for key, title in OTHERS.items():
        table = f"<!-- This section needs a table: {TABLES[key]} -->" if key in TABLES else ""
        out.append(f'<section class="ch" id="{key}"><div class="w"><div class="sec"><h2>{title}</h2><span class="st none"><i>?</i>[Verdict]</span></div>'
                   f'<p class="lead">[Your judgment, or why this section is left out]</p>{table}<!-- FINDINGS --></div></section>')
    return "\n".join(out)


def shell():
    """The hand-fill page, made from the builder's own styles so the two can't drift."""
    sys.path.insert(0, str(ROOT / "tools"))
    import build_report
    toc = "".join(f'<li><a href="#{key}">{title}</a></li>' for key, title in OTHERS.items())
    return (SHELL % build_report.CSS).replace("[[OTHERS]]", others()).replace("[[TOC]]", toc)


def build():
    text = HEAD
    for name in FILES:
        body = (ROOT / name).read_text(encoding="utf-8").strip()
        text += f"\n---\n\n<!-- FILE: {name} -->\n\n{body}\n"
    return text + "\n<!-- END OF FILE: ALL_IN_ONE.md -->\n"


if __name__ == "__main__":
    target = ROOT / "ALL_IN_ONE.md"
    if "--check" in sys.argv:
        page = ROOT / "templates/page_shell.html"
        current = page.exists() and page.read_text(encoding="utf-8") == shell() and target.exists() and target.read_text(encoding="utf-8") == build()
        print("ALL_IN_ONE.md is current" if current else "ALL_IN_ONE.md is out of date")
        sys.exit(0 if current else 1)
    (ROOT / "templates/page_shell.html").write_text(shell(), encoding="utf-8")
    target.write_text(build(), encoding="utf-8")
    print("ALL_IN_ONE.md written")
