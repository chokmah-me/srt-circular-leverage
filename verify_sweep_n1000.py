"""Gate for paper v2.2 Sec. 5.7 / Table 3: rerun the n=1000 flag-order sweep at seeds 42, 123, 2026
and check every onset and jump location matches results/flag_order_sweep_n1000.json exactly."""
import json, subprocess, sys, tempfile
from pathlib import Path

ref = json.loads(Path("results/flag_order_sweep_n1000.json").read_text())
bad = []
with tempfile.TemporaryDirectory() as td:
    for sd in (42, 123, 2026):
        out = Path(td) / f"s{sd}.json"
        subprocess.run([sys.executable, "verify_flag_order.py", "--n-runs", "1000", "--seed", str(sd),
                        "--report-only", "--out", str(out)], check=True)
        got = json.loads(out.read_text())["orders"]
        for o, r in ref["orders"].items():
            for k, refk in (("onset", "onset_by_seed"), ("star", "star_by_seed")):
                g, w = round(got[o][k], 2), r[refk][str(sd)]
                if g != w:
                    bad.append(f"seed {sd} {o} {k}: got {g}, summary {w}")
print("\n".join(bad) or "all 24 values match")
sys.exit(1 if bad else 0)
