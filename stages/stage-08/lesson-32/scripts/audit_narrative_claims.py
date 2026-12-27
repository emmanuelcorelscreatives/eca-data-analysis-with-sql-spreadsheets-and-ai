#!/usr/bin/env python3
"""Gate 3: Extract every dollar figure, percentage, period & ranking claim from an AI memo and reconcile against golden truth."""
import json, re, sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
GOLDEN = json.loads((LAB / "golden/expected_q1_2027.json").read_text())

def build_allowed_numbers(g: dict) -> tuple[set[float], set[float]]:
    dollars = {round(g["total_revenue"], 2), round(g["total_margin"], 2)}
    pcts = {round(g["overall_margin_pct"], 2)}
    for v in g["by_region"].values():
        dollars.add(round(v["net_revenue"], 2))
        dollars.add(round(v["gross_margin"], 2))
        pcts.add(round(v["margin_pct"], 2))
    for v in g["by_channel"].values():
        dollars.add(round(v["net_revenue"], 2))
        pcts.add(round(v["margin_pct"], 2))
    return dollars, pcts

def audit_memo(memo_path: Path) -> list[str]:
    text = memo_path.read_text()
    allowed_dollars, allowed_pcts = build_allowed_numbers(GOLDEN)
    issues = []

    # 1) Check every dollar figure in the memo
    for raw in re.findall(r"\$([0-9,]+(?:\.[0-9]{1,2})?)", text):
        val = round(float(raw.replace(",", "")), 2)
        if not any(abs(val - a) < 0.01 for a in allowed_dollars):
            issues.append(f"HALLUCINATED DOLLAR FIGURE: '${raw}' does not match any verified query output")

    # 2) Check every percentage figure & flag 100x decimal-vs-percent unit errors (< 1.0%)
    for raw in re.findall(r"([0-9]+(?:\.[0-9]+)?)%", text):
        val = round(float(raw), 2)
        if val < 1.0:
            issues.append(f"UNIT-CONSISTENCY ERROR (100x): '{raw}%' looks like a raw decimal labeled as % (true margin ~47%)")
        elif not any(abs(val - a) < 0.02 for a in allowed_pcts):
            issues.append(f"HALLUCINATED PERCENTAGE: '{raw}%' does not match any verified query output")

    # 3) Check reporting period claims (must match Q1 2027, flag Q4 2026 / wrong quarter)
    for q in re.findall(r"\bQ[1-4]\s+202[0-9]\b", text):
        if q != GOLDEN["period_label"]:
            issues.append(f"WRONG TIME PERIOD: memo claims '{q}', but query covers '{GOLDEN['period_label']}' ({GOLDEN['date_min']}..{GOLDEN['date_max']})")

    # 4) Check top-region ranking claims ("<Region> led all regions")
    m = re.search(r"\b(East|North|South|West)\s+led\s+all\s+regions\b", text)
    if m and m.group(1) != GOLDEN["top_region"]:
        issues.append(f"WRONG RANKING CLAIM: memo says '{m.group(1)} led all regions', but verified leader is '{GOLDEN['top_region']}'")

    return issues

if __name__ == "__main__":
    targets = [Path(p) for p in sys.argv[1:]] or [
        LAB / "narratives/ai_hallucinated_memo.md",
        LAB / "narratives/audited_verified_memo.md",
    ]
    any_fail = False
    for p in targets:
        errs = audit_memo(p)
        if errs:
            print(f"\n[REJECTED] {p.name} ({len(errs)} narrative hallucinations caught):")
            for e in errs:
                print(f"  - {e}")
            any_fail = True
        else:
            print(f"\n[VERIFIED] {p.name} (0 hallucinations — all figures, units, period & rankings reconciled!)")
    sys.exit(1 if any_fail and len(sys.argv) > 1 else 0)
