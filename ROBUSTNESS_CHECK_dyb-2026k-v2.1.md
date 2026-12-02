# Robustness Check: Circular Leverage in Bank-NBFI SRT Networks (v2.1)

Mode: own-draft. Coverage: `dyb-2026k-circular-nw-risk-v2.1.md` (full text), `results/metric2_bdc_dispersion.csv`, `cockpit_metrics.csv`, `bdc_dispersion.py` status rule, `plot_metric2_sparkline.py`, `claim-manifest.json`. The frozen v2 surface `ROBUSTNESS_CHECK_dyb-2026k-v2.md` is read as prior evidence and is not edited. Not re-run: the 1,000-run publication sweep, flag-order experiments, the fine λ grid. Not opened this pass: ISDA PDFs, Lincoln LPMI, the Osberghaus and Schepens PDF. Surface: 16 rows frozen before any run in this pass; 0 post-freeze addenda.

## Verdict

Author-anchored surface for the new empirical claims (rows 6, 7, 11, 13, 15, plus the thin gate's location checks in row 1): the Q3 board is three red, two amber, one green; Metric 5's multiples match the paper's own inputs; Figure 7's last point is Q3 2026 at 0.049, amber. The thin gate (seed 42, n=80) returns λ_onset=0.90 and λ*=0.95. It does not re-establish the publication magnitude decimals.

Full surface: the v2 keystones are still in force and v2.1 still states them as findings. On a 0.01 grid the inherited check puts λ* at 0.99, the last interval, and random flagging moves onset to 0.55. Section 1 and §7.3 still call 0.95 a stable supervisory target. That one-line citation does not survive the inherited rows. The supervisory limit λ ≤ 0.30 does survive: it sits under every onset in the frozen v2 log, including 0.55.

Metric 2's Q3 amber survives either baseline. The Q1 red call is the seam. The CSV median of the eight 2023–24 rows is 0.0364735, and 0.073911 is above twice that, so the script and Figure 7 mark Q1 red. Twice the printed 0.037 is 0.074, and 0.073911 is not above 0.074. A reader who applies the printed denominator and the strict "above 2.0 times" rule gets amber for Q1. The paper's rounded sentence "0.074 (2.0 times, red)" hides that seam. No manuscript sentence was changed.

## Claim objects

### C1. Simulation location

| Component | Value | Locator |
|---|---|---|
| Outcome | mean cascade size vs λ, two-stage | Abstract, §5.1 |
| Exposure | λ, self-funded protection weight / total protection weight | §2 |
| Estimand | simulation invariance: λ_onset in 0.85–0.95, λ* ≈ 0.95, location invariant to density, κ, shock, tranche; magnitude 0.18 to 0.61 | Abstract, §5.4, §7.3 |
| Scope | random directed graphs, ranges in the v2 parameter table; no regulator | §3, §8 |
| Focal parameter | λ* ≈ 0.95; "the 95% threshold is therefore a stable target for supervision" | §1, §7.3 |

### C2. Q3 cockpit board

| Component | Value | Locator |
|---|---|---|
| Outcome | three red, two amber, one green as of Q3 2026 | Abstract, Table 2 |
| Exposure | six public proxies, quarterly | §6 |
| Estimand | snapshot classification under stated rules | Table 2 |
| Scope | Q1–Q3 2026 readings, not a forecast | Table 2 caption |
| Focal parameter | 3 / 2 / 1 color count | Abstract |

### C3. Metric 2

| Component | Value | Locator |
|---|---|---|
| Outcome | Q3 2026 dispersion 0.049, amber (1.35×) | §6 Metric 2, Figure 7 |
| Exposure | quarter-rebased median daily cross-sectional std, 15-name panel | §6 Metric 2 |
| Estimand | status vs 2023–2024 median 0.037: red above 2.0×, amber above 1.25× | §6 Metric 2 |
| Scope | series cut at Q3 2026 | Figure 7, plot script cutoff |
| Focal parameter | 0.049 amber; Q1 0.074 red; Q2 0.047 amber | §6 Metric 2 |

### C4. Metric 5

| Component | Value | Locator |
|---|---|---|
| Outcome | Q3 2026 index notional $5.9T, red at 2.07× | §6 Metric 5, Table 2 |
| Exposure | ISDA SwapsInfo index credit derivatives traded notional | §6 Metric 5 |
| Estimand | level vs 2023–2024 median quarter $2.85T: red above 2.0× ($5.7T), amber above 1.25× ($3.6T) | §6 Metric 5 |
| Scope | US-reported quarterly notional; FINDX not scored | §6 Metric 5 |
| Focal parameter | $5.9T red; Q2 $5.1T amber; Q1 $7.4T red | §6 Metric 5 |

## Frozen perturbation surface

16 rows. Locked before `verify_srt_claims.py`, before `plot_metric2_sparkline.py`, and before the arithmetic below the ledger. Inherited rows are judged from the frozen v2 file. They are not new Monte Carlo.

| # | Axis | Ns | Tier | Baseline | Perturbed | Estimand | Load-bearing for | Given as | Run plan |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Thin claim gate | rc | T0 | λ_onset 0.90, λ* 0.95, two-stage, nonlinear | `python verify_srt_claims.py` | preserving | C1 | measured | run |
| 2 | Fine grid, inherited | infer | T1 | λ* = 0.95 on 0.05 grid | v2 row 12: 0.01 grid returns 0.99 | preserving | C1 | measured in v2 check | not re-run |
| 3 | Flag order, inherited | rc | T3 | largest-first, onset ~0.90 | v2 row 15: random 0.55, per-fund 0.70, smallest-first 0.05 | preserving | C1 | unstated in v2.1 text | not re-run |
| 4 | "95% stable target" still in v2.1 | quote | T0 | §1 and §7.3 as written | one-line citation after the v2 keystones | preserving | C1 | headline | judge text |
| 5 | λ ≤ 0.30 vs inherited onsets | quote | T1 | limit 0.30 | lowest inherited onset 0.55 | preserving | policy | stated | judge |
| 6 | Q3 color count | rc | T0 | 3 red, 2 amber, 1 green | count Table 2 Q3 column | preserving | C2 | snapshot | arithmetic |
| 7 | Metric 2 printed levels | rc | T0 | 0.074 / 0.047 / 0.049 | CSV B_norm_px_med | preserving | C3 | measured | arithmetic |
| 8 | Printed baseline 0.037 | infer | T3 | 0.037 | median of the eight 2023–24 CSV rows | preserving | C3 | rounded | arithmetic |
| 9 | Q1 status at the 2.0× seam | diag | T3 | Q1 red, "2.0 times" | strict `>` rule on unrounded value vs 0.037 and vs CSV median | preserving | C3 | judgment threshold | arithmetic |
| 10 | Measure A sentence | diag | T1 | "same direction but never reaches red" | A_ret_std_status column | preserving | C3 aside | stated check | arithmetic |
| 11 | Metric 5 multiples and $5.7T | rc | T0 | 2.6×, 1.8×, 2.07×, red line $5.7T | divide the paper's own quarter levels by 2.85 | preserving | C4 | measured inputs | arithmetic |
| 12 | Metric 3 at 6.0% | diag | T2 | amber, "red above 6%" | equality vs strict `>` | preserving | C2 | judgment threshold | judge text |
| 13 | Figure 7 last point | rc | T0 | caption 0.049 amber, ends Q3 | redraw from CSV, cutoff 2026-09-30 | preserving | C3 | measured | run script |
| 14 | λ_trigger quotation | quote | T1 | ranks, not thresholds; weights are judgment | one-line cite of "~0.6" | preserving | C2 | stated caveat | judge text |
| 15 | "Three upstream red, two amber" | quote | T0 | §6 closing sentence | Table 2 Q3, metrics 1–5 | preserving | C2 | snapshot | arithmetic |
| 16 | Density and δ headlines | quote | T1 | λ* = 0.95 every d; δ = 0.15 leaves λ* | v2 check already moved λ* off 0.95 on a fine grid | preserving | C1 | measured on coarse grid | not re-run |

Axis-discovery items with no row: imputation, winsorization, and survey microdata (no microdata in the repo); a new adversarial topology (v2 row 19 already not run; another builder is out of this pass); seed and 1,000-run magnitude decimals (inherited, not re-run); Figures 1–6 pixels (simulation not regenerated); ISDA and Lincoln primary PDFs (not opened; rows 11 and 12 use the manuscript's stated inputs only).

## Survival table

| Claim | A1 params | A2 assumptions | A3 re-derivation | A4 diag | A5 alt model | A6 quotation | Overall T0-2 | Overall all |
|---|---|---|---|---|---|---|---|---|
| λ_onset 0.90 and λ* 0.95 on the paper's grid | survives (gate) | n.a. this pass | survives location; magnitude decimal not the 1,000-run | n.a. | inherited: flips under flag order | flips: "stable 0.95 target" | survives on the coarse grid | flips |
| Density scales magnitude, location fixed | not re-run | n.a. | inherited v2 | inherited fine grid keeps the shape | inherited | survives as a coarse-grid statement | survives | weakens |
| λ ≤ 0.30 is below the zone | n.a. | survives | survives vs onset 0.55 | survives | survives | survives | survives | survives |
| Q3 board 3 red / 2 amber / 1 green | survives | survives | survives Table 2 count | survives | n.a. | survives | survives | survives |
| Metric 2 Q3 0.049 amber, 1.35× | survives | survives | 0.04943 / 0.03647 = 1.355 | survives | n.a. | weakens if the denominator is the printed 0.037 (1.336×) | survives | weakens |
| Metric 2 Q1 red at 2.0× | weakens | survives on script median | 0.073911 > 2×0.03647; not > 2×0.037 | flips under printed 0.037 and strict > | n.a. | weakens | weakens | weakens |
| Metric 5 $5.9T red, 2.07×, line $5.7T | survives | survives | 5.9/2.85=2.070; 2×2.85=5.70 | survives | n.a. | survives | survives | survives |
| Figure 7 ends Q3 at 0.049 amber | survives | n.a. | redraw matches CSV | survives | n.a. | survives | survives | survives |

## Keystones

1. Flag order and grid, inherited from the frozen v2 check (rows 2 and 3 here; v2 rows 12 and 15). v2.1 still says the transition location is invariant and that 0.95 is a stable supervisory target (§1, §5.4, §7.3, §8). The inherited recomputation says λ* is the last grid interval and that onset moves to 0.55 under random flagging. Cheapest sentence, if you want it later: in §7.3, say the 0.95 figure is the cliff on the 0.05 grid under largest-first flagging, and that the λ ≤ 0.30 limit is the claim that does not depend on that convention. Not applied in this pass.

2. Metric 2 denominator (rows 8 and 9). Script baseline 0.0364735, printed baseline 0.037. Q3 stays amber on both (1.355× and 1.336×). Q1 is red on the script baseline (2.026×) and not red on the printed baseline under a strict greater-than (1.998×). The CSV status and the redrawn square follow the script. Cheapest sentence, if you want it later: print the baseline as 0.0365, or say Q1 is red against the unrounded median and sits on the rounded 2.0× line. Not applied in this pass.

3. Metric 3 equality (row 12). The prose already says the 6.0% print is on the red line and that red means above 6%, so amber is the rule they stated. No change.

## Scope limits (explore/)

A regulator or lender-of-last-resort actor, and a non-random topology, change the mechanism set. v2.1 already lists both under limitations. They are not fragility of the stated estimand.

## Perturbation log

Row 1, recomputed. `python verify_srt_claims.py` exit 0. seed 42, n_runs=80, 2.4s. λ_onset=0.90, λ*=0.95, μ(0)=0.0850, μ(1)=0.3129, μ(1)/μ(0)=3.681, max_jump/early_max=12.12. Location matches the paper. The paper's 0.29 at λ=1 is the 1,000-run figure; this gate is not that sweep. `results/srt_claim_verify.json` differed only in `elapsed_sec` and was restored.

Row 2, not re-run. Frozen v2 row 12: on a 0.01 grid from 0.85 to 1.0 the detector returns 0.99, and the jump sits between 0.99 and 1.00.

Row 3, not re-run. Frozen v2 row 15: random flagging, onset 0.55; per-fund, 0.70; smallest-first, jump at 0.05.

Row 4, judged. §1: "The 95% threshold is therefore a stable target for supervision." §7.3 repeats "stable target." The skeptic paragraph does say the 0.95 stability is a property of the simulated random graph. The contribution sentence and §7.3 do not carry that limit. One-line citation of 0.95 as a physical constant still fails.

Row 5, judged. λ ≤ 0.30 is below 0.55, the lowest onset in the inherited flag-order log, and below the paper's 0.85 floor. Survives.

Row 6, recomputed from Table 2 Q3. Ranks 1–6: red, amber, amber, red, red, green. Count 3 / 2 / 1. Matches the abstract.

Row 7, recomputed from the CSV. Q1 0.073911 prints as 0.074. Q2 0.046995 prints as 0.047. Q3 0.04943 prints as 0.049. Statuses RED, AMBER, AMBER. Matches.

Row 8, recomputed. Eight 2023–24 values, even count, median 0.0364735. Printed 0.037 is that median rounded to three decimals. 1.25× and 2.0× of the unrounded median are 0.04559 and 0.07295. Of 0.037 they are 0.04625 and 0.074.

Row 9, recomputed. Q1 0.073911 / 0.0364735 = 2.026, above 2, CSV status RED. 0.073911 / 0.037 = 1.998, not above 2. Q2 1.288× and 1.270×, amber either way. Q3 1.355× and 1.336×, amber either way. The 1.35× in the prose matches the unrounded median, not 0.037.

Row 10, recomputed. Measure A statuses in the CSV are only GREEN and AMBER, so "never reaches red" holds. "Same direction" does not: Q1 2026 A is AMBER while B is RED; Q2 and Q3 2026 A are GREEN while B is AMBER. The scored measure is B. The aside overstates agreement.

Row 11, recomputed from the eight quarters named in §6. Sorted 2.2, 2.5, 2.7, 2.8, 2.9, 3.5, 3.7, 3.8. Median 2.85. Red line 5.70, printed $5.7T. Amber line 3.5625, printed $3.6T. Q1 7.4/2.85=2.596 (printed 2.6, red). Q2 5.1/2.85=1.789 (printed 1.8, amber). Q3 5.9/2.85=2.070 (printed 2.07, red). The primary PDFs were not opened.

Row 12, judged. Prose: bad-PIK stock 6.0%, red above 6%, so the metric moves to amber. The equality case is stated. Survives as a boundary call.

Row 13, recomputed. `python plot_metric2_sparkline.py` wrote `figures/fig7_metric2_dispersion.pdf`, `figures/fig7_metric2_dispersion.png`, and the repo-root PNG. Cutoff in the script is 2026-09-30. The redrawn figure labels Q1 2026 0.074 with a red square and the last point 0.049 with an amber triangle. The x-axis ends at Q3. Figures 1–6 were not regenerated.

Row 14, judged. §6 says the weights are judgment, the λ_trigger numbers are ranks, and Table 2 rounds to one decimal. The caption says the readings are snapshots, not model output. A one-line cite of "triggers at 0.6" drops that caveat. The paper already warns against it.

Row 15, recomputed. Closing §6 sentence: three upstream red, two amber, SOFR-OIS green. Metrics 1–5 in Q3 are red, amber, amber, red, red. Matches.

Row 16, not re-run. §5.4 and §5.5.1 still report λ*=0.95 at every density tested and at δ=0.15. That matches the coarse grid. It does not mention the fine-grid result in the frozen v2 check.

Denominator: 12 rows executed or judged in this pass, 4 inherited and not re-run (rows 2, 3, 16, and the magnitude half of row 1). 16/16 have a log line.

## What this check could not do

The 1,000-run sweep was not repeated, so the paper's cascade-size decimals (0.29 at λ=1, 0.18 to 0.61 across density, 0.007 between the two δ curves) were not recomputed. The thin gate's μ(1)=0.3129 is a smaller Monte Carlo and is not a correction of those decimals.

Flag order, the 0.01 grid, seed variation, and heterogeneous buffers were not re-run. Their results are the frozen v2 log. If that log were wrong, rows 2, 3, and 16 would be wrong with it.

ISDA's Q3 review, the Lincoln Q3 print, and the CLO spread source were not opened. Metric 5 arithmetic checks internal consistency of the numbers printed in §6. It does not confirm that ISDA printed $5.9T. Metric 4's "widened again" has no new basis-point gap in the table, so it was not recomputed.

Measure A's "same direction" failure is an aside. It does not move Table 2, which scores measure B.
