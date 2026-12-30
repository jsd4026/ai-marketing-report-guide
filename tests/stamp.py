#!/usr/bin/env python3
"""Put a fresh code in the last line of every file in docs/. Run it after you edit one.

The AI copies the code into its runbook, which shows that it opened the whole file.
"""
import hashlib
import pathlib
import re

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
END = re.compile(r"<!-- END OF FILE: (docs/\w+\.md)(?:\. Code: \w+)? -->\s*\Z")


def stamped(text):
    body = END.sub("", text)
    name = END.search(text).group(1)
    return f"{body}<!-- END OF FILE: {name}. Code: {hashlib.sha256(body.encode()).hexdigest()[:4]} -->\n"


if __name__ == "__main__":
    for path in sorted(DOCS.glob("*.md")):
        path.write_text(stamped(path.read_text(encoding="utf-8")), encoding="utf-8")
