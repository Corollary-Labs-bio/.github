#!/usr/bin/env python3
"""Refresh the figures in profile/README.md from the public catalogue.

    python3 scripts/update_stats.py

Counts the entries in https://corollary-labs.com/llms.txt and rewrites the
table between the stats markers. Standard library only.
"""

import re
import sys
import urllib.request
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "profile" / "README.md"
START, END = "<!-- stats:start -->", "<!-- stats:end -->"

request = urllib.request.Request("https://corollary-labs.com/llms.txt", headers={"User-Agent": "corollary-profile-stats"})
text = urllib.request.urlopen(request, timeout=120).read().decode("utf-8")


def entries(title: str) -> list[str]:
    match = re.search(rf"^## {re.escape(title)}[^\n]*\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    if not match:
        raise SystemExit(f"llms.txt has no section starting with {title!r}")
    return [line for line in match.group(1).splitlines() if line.startswith("- [")]


models = entries("AI models")
counts = {
    "models": len(models),
    "runnable": sum(line.rstrip().endswith("; runs online)") for line in models),
    "programs": len(entries("Bioinformatics programs")),
    "databases": len(entries("Scientific databases")),
    "pipelines": len(entries("nf-core pipelines")),
    "datasets": len(entries("Datasets")),
}
# Some listed databases are described but not wired; the catalogue states how many are queried live.
live = re.search(r"([\d,]+) scientific databases queried live", text)
if not live:
    raise SystemExit("llms.txt no longer states how many databases are queried live.")
counts["databases_live"] = int(live.group(1).replace(",", ""))
if counts["databases_live"] > counts["databases"]:
    raise SystemExit(f"Implausible counts {counts}; leaving the README alone.")
if counts["models"] < 100 or counts["runnable"] < 50 or min(counts.values()) < 10:
    raise SystemExit(f"Implausible counts {counts}; leaving the README alone.")

table = f"""{START}
| | |
|---|---|
| **{counts['runnable']:,}** of {counts['models']:,} open scientific AI models | run online: structure prediction, protein design, docking, genomics, chemistry, imaging |
| **{counts['databases_live']:,}** scientific databases | queried live by the agent, with no API key of your own |
| **{counts['programs']:,}** bioinformatics programs · **{counts['pipelines']:,}** nf-core pipelines | installed and run for you |
| **{counts['datasets']:,}** datasets | browse rows, schema and statistics in the browser |
{END}"""

readme = README.read_text()
if START not in readme or END not in readme:
    raise SystemExit("The stats markers are missing from profile/README.md.")
README.write_text(re.sub(rf"{re.escape(START)}.*?{re.escape(END)}", lambda _: table, readme, flags=re.S))
print(counts, file=sys.stderr)
