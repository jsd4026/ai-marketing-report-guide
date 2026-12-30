"""A small made-up report that passes every check. The tests break copies of it."""
import copy

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import check_report as rules  # noqa: E402

GONE = {"searched": "Read all six pages linked from the menu, and searched the name and town in a search tool",
        "confidence": "Medium", "normal": "Not explained by age: this is a first-week job"}
TITLES = {"brand": "Brand and message", "website": "Website and inquiries", "seo": "Search engines (SEO)",
          "local": "Local search", "ai": "AI search (AEO and GEO)", "ads": "Ads", "social": "Social and video",
          "reviews": "Reviews", "partners": "Referrals, partners and email", "competitors": "Competitors and market",
          "tracking": "Tracking"}


def make():
    sections, actions = [], []
    for n, one in enumerate(rules.SECTIONS, 1):
        section = {"id": one, "title": TITLES[one], "intro": "A clear start, with one thing to settle.", "e": [],
                   "findings": [{"id": f"F{n}", "title": "The menu lists 6 services", "text": "Each has its own page.",
                                 "matters": "Buyers can go straight to what they need.", "how": "Seen. Read the menu.",
                                 "sure": "High", "wrong_if": "another menu shows on phones.", "actions": [f"A{n}"], "e": ["E1"]}]}
        if one in rules.NEED_TABLE:
            section["tables"] = [{"title": "What we checked", "columns": ["Firm", "Reviews"], "us_row": 0,
                                  "rows": [["Riverbend", "41"], ["Hartwell", "212"]], "note": "Counts from one day.", "e": ["E2"]}]
        sections.append(section)
        actions.append({"id": f"A{n}", "phase": ("30", "60", "90", "365")[n % 4], "title": "Add the towns to each service page",
                        "why": "Neighbors can see you cover them.", "owner": "Whoever runs the website", "effort": "Low, about two hours",
                        "cost": "Free", "impact": "High", "steps": ["Open the first page.", "Add 3 towns."], "copy": "We fit water heaters in Millbrook.",
                        "measure": "Each page names your towns. Watch calls that mention them.", "findings": [f"F{n}"], "e": []})
    sections[8]["charts"] = [{"title": "Google reviews", "unit": "reviews", "note": "Counts on one day. They don't show quality.", "e": ["E2"],
                              "items": [{"label": "Riverbend", "value": 41, "us": True}, {"label": "Hartwell", "value": 212}]}]
    return {
        "business": {"name": "Riverbend Plumbing", "url": "https://riverbend.example", "what": "Home plumbing in Millbrook", "started": "2026-10-01"},
        "prepared": {"title": "Marketing audit and growth plan", "for": "Sam Lee", "by": "A. Consultant", "date": "2026-12-14"},
        "summary": {"headline": "Easy to trust, hard to find.", "paragraphs": ["The menu lists 6 services."],
                    "facts": [{"value": "41", "label": "Google reviews"}], "priorities": ["A1", "A2", "A3"], "e": []},
        "working": [{"title": "Real photos", "text": "The team page shows 4 people.", "e": ["E3"]}],
        "scorecard": [{"theme": TITLES[s], "section": s, "verdict": "Solid", "basis": "Clear, with one thing to settle.", "e": []} for s in rules.SECTIONS],
        "channels": [
            {"group": "Website", "name": "Home page", "status": "Working", "what": "Clear at a glance.", "e": ["E1"]},
            {"group": "Social", "name": "Instagram", "status": "Open lane", "what": "We found no account.", "e": ["E1"], "absence": dict(GONE)},
            {"group": "Tracking", "name": "Search Console", "status": "Unknown", "what": "Only the owner can see this.", "discovery": "D1"}],
        "sections": sections, "plan_intro": "What could cause trouble comes first.", "actions": actions,
        "discovery": [{"id": "D1", "channel": "Search Console", "question": "Is it set up?", "who": "The owner", "how": "Sign in and look.", "changes": "Which pages to fix first."}],
        "agreed": [{"what": "Main service", "answer": "Water heaters", "confirmed": "Yes"}],
        "method": {"paragraphs": ["Public pages only."], "refused": [{"source": "Yelp", "what": "robots.txt refuses automated tools", "settle": "A person looks"}], "too_new": ["Past versions of the site"]},
        "sources": [
            {"id": "E1", "kind": "Seen", "name": "Services menu", "url": "https://riverbend.example/services", "date": "2026-12-14", "counted": "Links in the Services menu", "showed": "6 services"},
            {"id": "E2", "kind": "Seen", "name": "Maps listings", "url": "https://www.google.com/maps?q=plumber", "date": "2026-12-14", "counted": "Reviews on each listing", "showed": "Riverbend 41, Hartwell 212"},
            {"id": "E3", "kind": "Seen", "name": "About page", "url": "https://riverbend.example/about", "date": "2026-12-14", "counted": "People in the photo", "showed": "4 people"}]}


def fresh():
    return copy.deepcopy(make())
