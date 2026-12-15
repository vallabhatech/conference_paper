"""Refresh the canonical rule index and reproducible session handoff from the repo root."""
from pathlib import Path
import hashlib
import re
import subprocess
import xml.etree.ElementTree as ET
from zipfile import ZipFile

root = Path(__file__).resolve().parent.parent
conference = root / "conference"
rules = conference / "RULES_CONSOLIDATED.md"
old = rules.read_text() if rules.exists() else ""
sources = sorted(p for p in root.rglob("*") if p.is_file() and (
    (p.suffix.lower() in {".pdf", ".pptx", ".txt", ".docm"} and
     not set(p.relative_to(root).parts) & {"paper", "build", ".git"})
    or p.relative_to(root).parts[0] in {"styles", "templates", "editor"}))
manifest = []
extracts = []
for p in sources:
    name = p.relative_to(root).as_posix()
    digest = hashlib.sha256(p.read_bytes()).hexdigest()
    manifest.append(f"| {name} | {p.suffix[1:]} | `{digest}` |")
    if p.suffix not in {".pdf", ".pptx", ".docm", ".txt"}:
        continue
    start = f"<!-- extract {name} {digest} -->\n"
    end = "\n<!-- end extract -->"
    if start in old:
        content = old.split(start, 1)[1].split(end, 1)[0]
    elif p.suffix == ".pdf":
        content = subprocess.check_output(["pdftotext", "-layout", str(p), "-"]).decode()
    elif p.suffix in {".docm", ".pptx"}:
        with ZipFile(p) as z:
            parts = [n for n in z.namelist() if re.fullmatch(r"word/document.xml|ppt/slides/slide\d+.xml", n)]
            parts.sort(key=lambda n: int((re.findall(r"\d+", n) or ["0"])[0]))
            paragraphs = [el for n in parts for el in ET.fromstring(z.read(n)).iter() if el.tag.endswith("}p")]
            content = "\n".join("".join(t.text or "" for t in el.iter() if t.tag.endswith("}t")) for el in paragraphs)
    else:
        content = p.read_text(errors="replace")
    content = content.replace("\f", "\n").strip()
    extracts.append(f"<details><summary>{name}</summary>\n\n{start}{content}{end}\n\n</details>")
header = "# Consolidated conference rules\n\n"
index = "\n\n## Source manifest\n\n| Path | Type | SHA-256 |\n|---|---|---|\n"
fingerprint = hashlib.sha256("\n".join(manifest).encode()).hexdigest()
reviewed = (conference / "reviewed.sha256").read_text().strip()
review = ("Source inventory matches the last editorial review." if fingerprint == reviewed else
          f"[TODO] Source inventory changed. Reconcile the extracts with policy.md before marking the new digest reviewed: {fingerprint}")
rules.write_text(header + (conference / "policy.md").read_text() + "\n" + review + index + "\n".join(manifest)
                 + "\n\n## Extracted source text\n\n" + "\n\n".join(extracts) + "\n")
pdf = root / "build/conference_paper.pdf"
info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
pages = re.search(r"^Pages:\s+(\d+)", info, re.M)[1]
todos = [f"- {p.relative_to(root)} — {item}" for p in sorted((root/"paper").rglob("*.tex"))
         for item in re.findall(r"%\s*\[TODO:\s*(.*?)\]", p.read_text())]
(conference / "ACTIVE_CONTEXT_PROMPT.md").write_text(
    "# Continue the ICCNOVA manuscript\n\nWork in vallabhatech/conference_paper. Read conference/RULES_CONSOLIDATED.md through the manifest. Open only changed source extracts. "
    "Read paper/main.tex and its included files in paper/sections/, paper/references.bib and paper/experiments/ffpp-c23-pilot/PILOT_METHODS_AND_LIMITATIONS.md. Verify numbers against the named CSVs in the rules. "
    "Use svproc, spmpsci and 8–12 pages. Preserve the distinction between seed 42 and the three-seed mean. "
    f"Last build: {pages} pages. Rebuild with bash conference/build.sh, then python3 conference/consolidate.py. "
    "CI publishes refreshed artifacts. Review source changes before updating conference/reviewed.sha256.\n\n"
    + review + "\n\n## Open author checks\n\n" + "\n".join(todos) + "\n")
