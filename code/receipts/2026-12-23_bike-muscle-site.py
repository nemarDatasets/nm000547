"""Measurement site of the sub-bike recordings vs what the nm000547 files state (receipt).

python 2026-12-23_bike-muscle-site.py <nm000547 clone> <Europe PMC search result JSON for DOI:10.1364/boe.403327>

The JSON is the response of
https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1364/boe.403327&resultType=core&format=json
Reads only the two paths given; prints text matches.
"""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

clone, epmc = Path(sys.argv[1]), Path(sys.argv[2])
head = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
print("nm000547 HEAD:", head.stdout.strip())
print("Europe PMC JSON sha256:", hashlib.sha256(epmc.read_bytes()).hexdigest())
record = json.loads(epmc.read_text("utf8"))["resultList"]["result"][0]
print("record:", record["doi"], record.get("pmcid"), "|", record["title"])
for sentence in re.split(r"(?<=\.) ", re.sub(r"<[^>]+>", "", record["abstractText"])):
    if "bike" in sentence:
        print("abstract:", sentence)

site = re.compile(r"muscle|vastus|thigh|quadriceps", re.IGNORECASE)
files = [clone / "README.md", clone / "participants.tsv"] + sorted(clone.glob("sub-bike*/nirs/*[_.]*"))
files = [f for f in files if f.suffix in (".md", ".tsv", ".json")]
print("\n| file | mentions muscle / vastus / thigh / quadriceps |\n|---|---|")
for f in files:
    hits = [line.strip() for line in f.read_text("utf8").splitlines() if site.search(line)]
    print(f"| {f.relative_to(clone)} | {'; '.join(hits) or 'no'} |")
print(f"\ncoverage: README.md, participants.tsv and {len(files) - 2} sub-bike sidecars")
