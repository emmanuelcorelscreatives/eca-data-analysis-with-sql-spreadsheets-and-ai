#!/usr/bin/env python3
"""Lesson 32 Challenge Solution: Catch 2 channel hallucinations & verify corrected brief."""
import json, sys, tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(LAB / "scripts"))
from audit_narrative_claims import audit_memo

bad_memo = LAB / "narratives/challenge_ai_channel_memo.md"
bad_errs = audit_memo(bad_memo)
print(f"Seeded AI channel memo errors caught ({len(bad_errs)}):")
for e in bad_errs:
    print(f"  - {e}")
assert len(bad_errs) == 2, f"Expected 2 hallucinations, got {len(bad_errs)}"

g = json.loads((LAB / "golden/expected_q1_2027.json").read_text())
ch = g["by_channel"]
fixed_text = (
    f"# Channel Brief — HarborMart {g['period_label']} (Audited)\n\n"
    f"In {g['period_label']}, Store led all channels with **${ch['Store']['net_revenue']:,.2f}** in revenue "
    f"and a **{ch['Store']['margin_pct']:.2f}%** gross margin, followed by Web (**${ch['Web']['net_revenue']:,.2f}**) "
    f"and Mobile (**${ch['Mobile']['net_revenue']:,.2f}**).\n"
)
with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as tf:
    tf.write(fixed_text)
    tmp_p = Path(tf.name)
try:
    good_errs = audit_memo(tmp_p)
    assert len(good_errs) == 0, f"Unexpected errors on corrected memo: {good_errs}"
    print("Corrected channel brief verified: 0 hallucinations!")
finally:
    tmp_p.unlink(missing_ok=True)
print("CHALLENGE PASSED!")
