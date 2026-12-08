# Changelog

All notable changes to this companion repository are documented here.

## [2.2-draft] (unreleased, 2026-12-08), paper v2.2 correction draft

- Paper v2.2 draft (`dyb-2026k-circular-nw-risk-v2.2.md`, built from v2.1 by `PATCH_dyb-2026k-v2.2.md`, 37 OLD/NEW pairs). Not minted; v2.1 file untouched
- Correction: v2.1 called the transition location invariant, λ* ≈ 0.95 a stable supervisory target, and proposed λ ≤ 0.30. Onset depends on the unstated self-funding assignment rule: 0.90-0.95 largest-first, 0.60 random, 0.30-0.35 whole-fund, 0.05-0.10 smallest-first (n_runs=1000, seeds 42/123/2026). Evidence: frozen v2 robustness check rows 12 and 15; `results/flag_order_sweep_n1000.json`
- New §5.7 and Table 3; §7.3 rewritten (λ ≤ 0.30 withdrawn; ask is λ plus the share of protection from sellers with no independent funding line); new §8 limitation; all invariance statements qualified "under the default assignment rule"; λ* read as a jump between 0.95 and 1.0
- `verify_flag_order.py`: `--n-runs`, `--seed`, `--out`, `--report-only` (defaults unchanged: n=80, seed 42). New gate `verify_sweep_n1000.py` (claim `v2.2-assignment-rule`); new `integrity-manifest-v2.2.json`; gate evidence in `results/v2.2/`
- Brief draft updated to the n=1000 numbers; `integrity-manifest-brief.json` rebound to the sweep summary

## [2.1] — 2026-11-26 — paper v2.1

- Paper v2.1 (`dyb-2026k-circular-nw-risk-v2.1.md` / `.pdf`): empirical refresh only. No simulation re-run; λ_onset, λ*, density and δ results unchanged
- Cockpit Q3 2026 FINAL: 3 RED / 2 AMBER / 1 GREEN / 0 PENDING (v2: 5 RED / 1 GREEN at Q2/Q3). Metric 3 eased RED → AMBER on the Q3 bad-PIK print (6.0%, Lincoln LPMI, resolved 2026-11-16); Metric 5 resolved RED on ISDA Q3 ($5.9T, 2.07x the $2.85T median, resolved 2026-11-23)
- All ten [VERIFY] tags resolved and removed (ship decision pack 2026-11-24; fixes in commit 256e4a1); VERIFY_LOG rows closed (commit ab7d918). Three citations close as incomplete on publisher URL only (FT, Private Equity Wire, Bloomberg Deutsche Bank)
- New §2.5 field evidence: bank back-leverage tightening, Volta underwriting pullback, gate queues, data-centre SRTs bought by asset owners
- New §8 limitation: granular reference pools assumed; concentrated data-centre pools violate it
- `srt_simulation.py`: `COCKPIT_CURRENT` updated to Q3 2026 readings and thresholds; new `COCKPIT_AS_OF`; CSV columns now `current_value`, `threshold`, `as_of` (was `current_value_q1_2026`). Readings are display only and do not enter `lambda_trigger`, `lead_fraction` or rank
- Added `bdc_dispersion.py` (Metric 2) and `results/metric2_bdc_dispersion.csv`; market deps in `requirements-market.txt`, kept out of `requirements.txt` and out of `verify_srt_claims.py`
- Added Figure 7 (`plot_metric2_sparkline.py`): Metric 2 sparkline through Q3 2026, 1.25x / 2.0x reference lines. Simulation Figures 1-6 unchanged
- Alignment pass: Metric 5 red line frozen at $5.7T (2.0 × $2.85T), matching paper and VERIFY_LOG; patch $5.8T dropped. §6 no longer says metrics update monthly. Metric 6 30/50 bp lines labeled as companion tripwire, not the Q3 rule. `bdc_dispersion.py` drops the in-progress quarter instead of writing a Q4-partial row dated 2026-12-31
- Title page: Hebrew date for 26 November 2026 (16 Kislev 5787). Companion stress test: `ROBUSTNESS_CHECK_dyb-2026k-v2.1.md` (does not replace the frozen v2 surface). Figure 7 redrawn from the saved Metric 2 CSV; Figures 1–6 not regenerated
- Zenodo paper version [10.5281/zenodo.24743943](https://doi.org/10.5281/zenodo.24743943) (record 24743943), published 2026-12-02. Concept unchanged: `10.5281/zenodo.19632277`. Version notes, method statement, keywords, and related identifiers are on the published record (public revision 8, 2026-12-02). File preview and thumbnail are `fig1_phase_transition.png`.

### Restated (v2 readings changed under v2.1 rules)

- Metric 2 (BDC dispersion), Q2 2026: RED → AMBER. v2 was judged by eye; v2.1 pins the measure (15-name panel, quarter-rebased median daily std) and thresholds (1.25x / 2.0x the 2023-24 median). The old code threshold ("std dev > 15%") is dropped
- Metric 5 (CDS index volume), Q2 2026: RED → AMBER under the pinned level rule (1.25x / 2.0x the 2023-24 median quarter, ~$2.85T ISDA index notional). Q3 resolved RED 2026-11-23 ($5.9T)
- Metric 5, Q1 2026 figure and source replaced: "$4.5T, +69% YoY, record" (Kobeissi Letter, social media) → $7.4T, +39.8% YoY (ISDA SwapsInfo Q1 2026). Reading stays RED
- Metric 5 text: FINDX no longer described as a real-time price for private credit risk; it traded thinly (IFR, May 2026)

### Not adopted (failed verification)

- Moody's downgrade of major US banks (28 Sep 2026): aggregator only
- Tradeweb credit derivatives ADV as a Metric 5 input: single venue, rose while market-wide ISDA volume fell in Q2

## [Unreleased] — 2026-10-15 — Figure 1 axis labels (repo-only)

- Kept Figure 1 λ_onset / λ* labels fully inside the axes (`srt_simulation.py` + regenerated PNG/PDF)
- Repo companion only — no new Zenodo paper version; science path and claims unchanged

## [Unreleased] — 2026-09-04 — figure restyle (repo-only)

- Restyled Figures 1–6 (PNG/PDF): in-figure titles, reading guides, reserved title/footer bands
- Updated `srt_simulation.py` figure pipeline to match; science path and claims unchanged
- Repo companion only — no new Zenodo paper version; Zenodo PDF pin remains v2 `21995468`
- `ZENODO.md`: record legacy OSF paper mirrors refreshed for v2

## [Unreleased] — 2026-08-18 — robustness check (v2 companion)

- Added `ROBUSTNESS_CHECK_dyb-2026k-v2.md`: full-surface stress test of paper v2 (22 frozen rows; own-draft mode)
- Headline T0–T2 claims reproduce; keystones call out self-funding flag order and λ* grid/detector artifacts
- Repo companion only — no new Zenodo paper version
- Zenodo `21995468`: metadata note + `isSupplementedBy` URL to the GitHub robustness check (same DOI; file bucket locked without a new version)

## [2.0] — 2026-08-18 — paper v2

- Paper v2 (`dyb-2026k-circular-nw-risk-v2.md` / `.pdf`): Osberghaus and Schepens (2026) calibration, Figure 6 (δ = 0.15 vs 0.08), cockpit through Q2/Q3 2026, Tufte restyle of Figures 1–5
- Citation repairs: BIS/BCBS wording, Wosnitza and Sornette (2015), IMF (2025) for the 75% top-10 figure, Osberghaus monitoring and stock-date wording
- Release surfaces: `ZENODO.md`; `CITATION.cff` (concept `10.5281/zenodo.19632277`; v2 `10.5281/zenodo.21995468`)
- Thin claim gate still green (seed 42, n_runs=80): λ_onset=0.90, λ*=0.95, μ(1)/μ(0)=3.68

## [Unreleased] — 2026-08-18 — claim-gate re-verify

- Re-ran `srt-phase-transition` via `verify_claim_project.py`: **pass** (seed 42, n_runs=80, 6.4s)
- Observed values unchanged: λ_onset=0.90, λ\*=0.95, μ(1)/μ(0)=3.68, jump ratio=12.1
- Refreshed `results/` evidence, including `claim_verify_brief.md`
- README: dropped “new” labels; listed last-verified date and full evidence set

## [Unreleased] — 2026-08-17 — figure embeds

- Paper md now embeds Figures 1–5 (`fig1_phase_transition.png` … `fig5_density_sensitivity.png`) so Typora can export a figure-bearing PDF. No figure restyle.

## [Unreleased] — 2026-08-07

### Added

- **Computational claim gate** for load-bearing phase-transition claims:
  - `verify_srt_claims.py` — thin Monte Carlo harness (seed 42, n_runs=80)
  - `claim-manifest.json` — `cd-claim-gate/v1` claim `srt-phase-transition`
  - `results/` evidence: `claim_verify_meta.json`, `claim_verify_out.txt`,
    `srt_claim_verify.json`, `claim-holds-brief.md`
- README **Quickstart** now starts with the claim gate before full / `--quick` runs
- This CHANGELOG

### Notes

- Gate checks λ_onset / λ\* location, two-stage order, and nonlinearity — **not**
  a substitute for the publication 1000-run sweep or density magnitude claims
- Non-claims and residual risk: `results/claim-holds-brief.md`
- Re-run: `python verify_srt_claims.py` or
  `verify_claim_project.py --project .` from computational-claim-gate
