#!/usr/bin/env python3
"""Fail-closed structural checks for the discovery repository."""

from pathlib import Path
import json
import re
import sys


ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "DISCOVERY_INDEX.md",
    "CONTRIBUTING.md",
    "discoveries/AI-MATH-0001/README.md",
    "discoveries/AI-MATH-0001/THEOREM.md",
    "discoveries/AI-MATH-0001/PRIOR_ART.md",
    "discoveries/AI-MATH-0001/AUDIT.md",
    "discoveries/AI-MATH-0001/CLAIMS.json",
    "papers/phase-erasure-spectrum/MANUSCRIPT.md",
    "papers/phase-erasure-spectrum/SUBMISSION_CHECKLIST.md",
    "papers/phase-erasure-spectrum/REFERENCES.bib",
    "papers/phase-erasure-spectrum/paper.css",
    "output/pdf/README.md",
    "output/pdf/phase-erasure-spectrum.pdf",
    "archive/zotero/README.md",
    "archive/zotero/BIBLIOGRAPHY.bib",
    "verification/check_phase_fiber.py",
    "verification/check_spectrum_recursive.py",
    "killed/README.md",
    "research-programs/README.md",
    "research-programs/PROPERTY_AWARE_FIBERED_CERTIFICATES.md",
    "research-programs/CROSS_PROJECT_EVIDENCE.json",
    ".github/ISSUE_TEMPLATE/discovery.yml",
    ".github/ISSUE_TEMPLATE/audit.yml",
    ".github/workflows/verify.yml",
]

CLAIM_IDS = [
    "PEF-001",
    "PEF-002",
    "PEF-003",
    "PEF-004",
    "PEF-005",
    "PEF-006",
    "PEF-007",
]
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def main():
    failures = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            failures.append(f"missing required file: {relative}")

    theorem_path = ROOT / "discoveries/AI-MATH-0001/THEOREM.md"
    if theorem_path.is_file():
        theorem = theorem_path.read_text(encoding="utf-8")
        for claim_id in CLAIM_IDS:
            if claim_id not in theorem:
                failures.append(f"claim ID absent from theorem: {claim_id}")

    packet_path = ROOT / "discoveries/AI-MATH-0001/README.md"
    if packet_path.is_file():
        packet = packet_path.read_text(encoding="utf-8")
        if "**Status:** `candidate`" not in packet:
            failures.append("AI-MATH-0001 must expose candidate status")

    claims_path = ROOT / "discoveries/AI-MATH-0001/CLAIMS.json"
    if claims_path.is_file():
        try:
            claims = json.loads(claims_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as error:
            failures.append(f"invalid claim registry JSON: {error}")
        else:
            registered = {
                claim.get("claim_id") for claim in claims.get("claims", [])
            }
            for claim_id in CLAIM_IDS:
                if claim_id == "PEF-004":
                    if not {"PEF-004a", "PEF-004b"}.issubset(registered):
                        failures.append("claim registry must split PEF-004a/PEF-004b")
                elif claim_id not in registered:
                    failures.append(f"claim ID absent from claim registry: {claim_id}")

    evidence_path = ROOT / "research-programs/CROSS_PROJECT_EVIDENCE.json"
    if evidence_path.is_file():
        try:
            evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as error:
            failures.append(f"invalid cross-project evidence JSON: {error}")
        else:
            entries = evidence.get("entries", [])
            if not entries:
                failures.append("cross-project evidence must contain an entry")
            for entry in entries:
                command = entry.get("build_command", "")
                if not command.startswith("lake build "):
                    failures.append("cross-project Lean evidence lacks exact build command")

    for markdown in ROOT.rglob("*.md"):
        text = markdown.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            resolved = (markdown.parent / clean).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                failures.append(f"link escapes repository: {markdown.relative_to(ROOT)} -> {target}")
                continue
            if not resolved.exists():
                failures.append(f"broken relative link: {markdown.relative_to(ROOT)} -> {target}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        raise SystemExit(1)

    print(f"PASS repository structure ({len(REQUIRED)} required files, {len(CLAIM_IDS)} claim IDs)")


if __name__ == "__main__":
    main()
