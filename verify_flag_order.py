#!/usr/bin/env python3
"""Gate for the brief's flag-order claims (BRIEF_srt-five-checks_DRAFT_v1.md, Sec. 3).

Claims: the onset of the cascade jump depends on which protection positions are
flagged self-funded first. Brief states: largest-first ~0.90-0.95 (cliff 0.95),
random ~0.65, per-fund ~0.25, smallest-first jump at ~0.05; and every variant is
nonlinear (mu(1) well above mu(0)).
Re-flags networks built by srt_simulation.build_network; cascade engine unchanged.
Seeded; exit 0 iff all bands hold. Prints why each check fails.
"""
import sys, json, time, argparse
from pathlib import Path
import numpy as np
import srt_simulation as s

SEED, N_RUNS, SHOCK = 42, 80, 0.05
GRID = np.linspace(0.0, 1.0, 21)
# (onset band, star band) per order; bands wide enough for thin MC
BANDS = {  # brief v1 Sec. 3 values: 0.90 / 0.65 / 0.25 / 0.05 (+-0.10 for thin MC)
    "largest": ((0.80, 0.95), (0.90, 1.00)),
    "random":  ((0.55, 0.75), None),
    "perfund": ((0.15, 0.35), None),
    "smallest": ((0.00, 0.15), None),
}

def reflag(G, order, rng):
    prot = [(f, b, d["weight"]) for f, b, d in G.edges(data=True) if d["kind"] == "protection"]
    total = sum(w for _, _, w in prot)
    if order == "largest":
        prot.sort(key=lambda x: -x[2])
    elif order == "smallest":
        prot.sort(key=lambda x: x[2])
    elif order == "random":
        prot = [prot[i] for i in rng.permutation(len(prot))]
    elif order == "perfund":
        funds = sorted({f for f, _, _ in prot})
        rank = {f: i for i, f in enumerate(rng.permutation(funds).tolist())}
        prot.sort(key=lambda x: (rank[x[0]], -x[2]))
    lam = G.graph["lambda_target"]
    cum = 0.0
    for f, b, w in prot:
        is_self = cum / total < lam
        G[f][b]["self_funded"] = is_self
        G[b][f]["self_funded"] = is_self
        if is_self:
            cum += w
    G.graph["lambda_actual"] = cum / total
    return G

def sweep(order, rng):
    mu, sd = np.zeros(len(GRID)), np.zeros(len(GRID))
    for i, lam in enumerate(GRID):
        sizes = np.zeros(N_RUNS)
        for j in range(N_RUNS):
            G = reflag(s.build_network(lam=lam, rng=rng), order, rng)
            sizes[j] = s.run_cascade(G, shock_size=SHOCK, rng=rng)["cascade_size"]
        mu[i], sd[i] = sizes.mean(), sizes.std()
    return mu, sd

def main():
    global SEED, N_RUNS
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-runs", type=int, default=N_RUNS)
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--out", default="results/flag_order_verify.json")
    ap.add_argument("--report-only", action="store_true", help="write results, skip band asserts (for paper sweeps)")
    a = ap.parse_args()
    SEED, N_RUNS = a.seed, a.n_runs
    out, bad = {"seed": SEED, "n_runs": N_RUNS, "orders": {}}, []
    for order, (ob, sb) in BANDS.items():
        rng = np.random.default_rng(SEED)
        t0 = time.perf_counter()
        mu, sd = sweep(order, rng)
        on = float(s._find_lambda_onset(GRID, mu, sd, k=2.0))
        st = float(s._find_lambda_star(GRID, mu))
        rec = {"onset": on, "star": st, "mu0": float(mu[0]), "mu1": float(mu[-1]),
               "mu": [round(float(x), 4) for x in mu], "sec": round(time.perf_counter() - t0, 1)}
        out["orders"][order] = rec
        print(f"[{order}] onset={on:.2f} star={st:.2f} mu0={mu[0]:.4f} mu1={mu[-1]:.4f}")
        if not (ob[0] <= on <= ob[1]):
            bad.append(f"{order}: onset {on:.2f} outside {ob}")
        if sb and not (sb[0] <= st <= sb[1]):
            bad.append(f"{order}: star {st:.2f} outside {sb}")
        if order != "smallest" and not mu[-1] > 1.8 * mu[0]:
            bad.append(f"{order}: mu(1)={mu[-1]:.4f} not > 1.8*mu(0)={mu[0]:.4f}")
    # Bound claim the brief REMOVED: is any onset at or below 0.30?
    low = [o for o, r in out["orders"].items() if r["onset"] <= 0.30]
    out["orders_with_onset_le_0.30"] = low
    print(f"[bound] orders with onset <= 0.30: {low}")
    Path("results").mkdir(exist_ok=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out, indent=2))
    for m in bad:
        print("FAIL:", m, file=sys.stderr)
    if a.report_only:
        sys.exit(0)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
