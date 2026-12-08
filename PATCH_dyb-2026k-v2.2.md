# Patch list: dyb-2026k v2.1 → v2.2 (assignment-rule correction)

Target: `dyb-2026k-circular-nw-risk-v2.1.md`. Output: `dyb-2026k-circular-nw-risk-v2.2.md`, built by applying the pairs below in order (each OLD occurs exactly once in v2.1).

Why: v2.1 stated that the transition location is invariant, that λ* ≈ 0.95 is a stable supervisory target, and proposed λ ≤ 0.30. The frozen v2 robustness check (rows 12, 15) and the 2026-12-08 flag-order sweep (`verify_flag_order.py --n-runs 1000`, seeds 42/123/2026, `results/v2.2/`) show the onset depends on the unstated self-funding assignment rule: 0.90-0.95 / 0.60 / 0.30-0.35 / 0.05-0.10 for largest-first / random / whole-fund / smallest-first. Empirical sections and cockpit unchanged.

Legend: `OLD` = exact anchor in v2.1. `NEW` = replacement. P8c replaces the whole §7.3 body (from the OLD anchor to the `### 7.4` heading) with the text given.

---

## P0. Title page, Hebrew date (confirm with author)

OLD:
```
ט״ז כִּסְלֵו תשפ״ז
```
NEW:
```
כ״ח כִּסְלֵו תשפ״ז
```

## P1. Header version line + correction note

OLD:
```
v2.1: 26 November 2026 (v2: 17 August 2026; v1: 17 April 2026)  
```
NEW:
```
v2.2: 8 December 2026 (v2.1: 26 November 2026; v2: 17 August 2026; v1: 17 April 2026)  

**Correction in v2.2.** v2.1 stated that the transition location is invariant, that λ* ≈ 0.95 is a stable target for supervision, and proposed a supervisory limit of λ ≤ 0.30. All three depend on an unstated modeling choice: which protection positions are flagged as self-funded first. Under the default rule (largest positions first) onset sits at 0.90 to 0.95; under the three other rules tested it sits at 0.60, 0.30 to 0.35, and 0.05 to 0.10 (1,000 runs per λ value, three seeds; new §5.7). v2.2 qualifies every invariance statement, reads λ* as a jump between 0.95 and 1.0, withdraws the λ ≤ 0.30 limit, and replaces it with a disclosure ask that does not depend on the assignment rule (§7.3). The empirical sections and the cockpit are unchanged from v2.1.
```

## P2a. Abstract, simulation result

OLD:
```
The simulation shows a two-stage phase transition: cascade size first departs meaningfully from its baseline at $λ_{onset}$ ≈ 0.85–0.95 (the exact position depends on network density), then jumps sharply at λ* ≈ 0.95 where Dragon King events emerge from the loop mechanism itself. The transition *location* is invariant across network density, investor concentration, shock size, and tranche thickness; what density controls is cascade *magnitude* at high λ, which scales from 0.18 to 0.61 across the tested range.
```
NEW:
```
The simulation shows a two-stage phase transition whose location depends on which protection positions are self-funded. When the largest positions are self-funded first (the default), cascade size departs from its baseline at $λ_{onset}$ ≈ 0.90 to 0.95 and jumps between λ = 0.95 and 1.0, where Dragon King events emerge from the loop mechanism itself; under this rule the location does not move with network density, investor concentration, shock size, or tranche thickness, while density scales cascade *magnitude* at high λ from 0.18 to 0.61. Under three other assignment rules, onset falls to 0.60 (random), 0.30 to 0.35 (fund by fund), and 0.05 to 0.10 (smallest first). Under every rule, cascades start when protection sellers lose their last funding line that does not come from the originating bank.
```

## P2b. Abstract, closing ask

OLD:
```
One number, λ, would let supervisors place banks on the phase diagram. It is already known to each originating bank and is not reported.
```
NEW:
```
Two numbers, λ and the share of protection from sellers with no funding line outside the originating bank's group, would let supervisors place banks on the phase diagram. Both are already known to each originating bank and neither is reported. v2.2 withdraws the λ ≤ 0.30 limit proposed in v2.1.
```

## P3a. Expert summary

OLD:
```
it identifies a two-stage transition: first departure from baseline at $λ_{onset}$ ≈ 0.85–0.95, then a sharp jump at λ* ≈ 0.95 where Dragon King events emerge, cascades that cannot be diversified away because correlation is endogenous to the funding loop. The transition location is invariant across network density, concentration, and shock parameters; only cascade magnitude scales with density (0.18 to 0.61 across the tested range).
```
NEW:
```
it identifies a two-stage transition whose location depends on which positions are self-funded. Under the default largest-first rule, onset sits at 0.90 to 0.95 and a sharp jump between 0.95 and 1.0 marks where Dragon King events emerge, cascades that cannot be diversified away because correlation is endogenous to the funding loop; under other rules onset falls as low as 0.05 to 0.10 (§5.7). Under the default rule, cascade magnitude scales with density (0.18 to 0.61 across the tested range).
```

## P3b. Expert summary, policy line

OLD:
```
Critical policy implication: disclosure of λ would enable macroprudential supervision at a stable threshold.
```
NEW:
```
Policy implication: disclose λ together with the share of protection from sellers that have no independent funding line; no fixed λ threshold is safe on its own.
```

## P3c. Practitioner summary

OLD:
```
The danger zone starts around λ = 0.85–0.95, where λ is self-funded protection divided by total protection. Below that zone the system absorbs shocks; above it, cascades become self-reinforcing.
```
NEW:
```
Here λ is self-funded protection divided by total protection. In the simulation, cascades become self-reinforcing once the funds selling you protection lose their last credit line that does not come from you; depending on how your financing is spread across those funds, that can happen anywhere from λ = 0.05 to 0.95.
```

## P3d. General-public summary

OLD:
```
Researchers found that this arrangement stays stable up to a critical point around 95% self-funding, then suddenly becomes fragile.
```
NEW:
```
In the simulation, this arrangement stays stable until the funds run out of credit from anyone other than the bank, then suddenly becomes fragile; depending on which funds the bank finances, that point can come at 95% self-funding or at 5%.
```

## P3e. Skeptic summary, aggregate λ

OLD:
```
place aggregate self-funding at roughly 26%, well below the simulation's critical zone.
```
NEW:
```
place aggregate self-funding at roughly 26%, well below the default-rule critical zone but above the onset under smallest-first assignment.
```

## P3f. Skeptic summary, threshold stability

OLD:
```
The 0.95 threshold's stability across parameters is a property of the simulated random graph; real-world heterogeneity could shift it.
```
NEW:
```
The 0.95 location holds only under the default largest-first assignment rule; other rules move onset as low as 0.05 (§5.7), and real-world heterogeneity could shift it further.
```

## P3g. Decision-maker summary, the ask

OLD:
```
You need one number: λ, the fraction of SRT protection financed by the originating bank's own credit. It is already sitting in bank risk systems but is not reported. Disclosure would let you place institutions on a phase diagram with a stable critical zone at 0.85–0.95. The paper proposes a conservative supervisory limit of λ ≤ 0.30, far below the danger zone, with margin for error.
```
NEW:
```
You need two numbers: λ, the fraction of SRT protection financed by the originating bank's own credit, and the share of protection from sellers with no funding line outside that bank's group. Both are already sitting in bank risk systems; neither is reported. Where the critical zone sits depends on how self-funding is spread across sellers, so λ alone does not place an institution. v2.1 proposed a supervisory limit of λ ≤ 0.30; v2.2 withdraws it, because under one assignment rule cascades start at 0.05 to 0.10. The replacement is the second number above, plus an expectation that large sellers keep at least one committed line from outside the originating bank's group.
```

## P3h. Decision-maker summary, size of ask

OLD:
```
The policy ask is minimal: one Pillar 3 disclosure item, not new capital requirements or bans.
```
NEW:
```
The policy ask is minimal: two Pillar 3 disclosure items, not new capital requirements or bans.
```

## P4. §1 contribution 2

OLD:
```
Second, we show that the transition *location* is invariant across all structural parameters we tested (network density, investor concentration, shock size, tranche thickness): what density controls is cascade *magnitude* at high λ, not where the cliff sits. The 95% threshold is therefore a stable target for supervision.
```
NEW:
```
Second, we show that under the default assignment rule (largest self-funded positions first) the transition *location* does not move with network density, investor concentration, shock size, or tranche thickness, while density controls cascade *magnitude* at high λ. The location does move with the assignment rule itself (§5.7, new in v2.2), so no single λ value is a supervisory edge.
```

## P5a. §5.1, reading of λ*

OLD:
```
At default parameters, $λ_{onset}$ ≈ 0.90 and λ* ≈ 0.95.
```
NEW:
```
At default parameters, $λ_{onset}$ ≈ 0.90 and λ* ≈ 0.95. λ* is the left edge of the largest adjacent increase, so on a curve that is steepest at its right end it returns the last grid interval; on a 0.01 grid it returns 0.99. We read λ* as a jump lying between 0.95 and 1.0, not as a point at 0.95.
```

## P5b. §5.1, why the jump sits high

OLD:
```
That λ* sits near 0.95 rather than at, say, 0.5 is itself informative. The network tolerates substantial circular leverage as long as some independent financing exists.
```
NEW:
```
That λ* sits near 0.95 rather than at, say, 0.5 follows from the default assignment rule together with the cascade engine's rescue rule (§3.2): a called fund survives if another bank, not itself distressed, holds a credit line to it that is not self-funded. Flagging the largest positions first leaves each fund's smallest independent line in place until λ is close to 1. Under other assignment rules those lines disappear earlier, and so does the onset (§5.7).
```

## P6a. §5.3, κ result

OLD:
```
across all three settings, and cascade size
```
NEW:
```
across all three settings under the default assignment rule, and cascade size
```

## P6b. Figure 5 caption

OLD:
```
the cliff location is invariant, the height is not.
```
NEW:
```
under the default largest-first rule the cliff location does not move with d; the height does.
```

## P6c. §5.4, first finding

OLD:
```
First, the transition *location* is almost completely invariant:
```
NEW:
```
First, under the default assignment rule the transition *location* is almost completely invariant:
```

## P6d. §5.4, policy sentence

OLD:
```
The policy implication is that the 95% threshold is a reliable target for supervision across realistic network topologies; what network density controls is how bad the cascade becomes once that threshold is crossed.
```
NEW:
```
Density controls how bad the cascade becomes once the threshold is crossed. Where the threshold sits is decided by the assignment rule (§5.7), which density does not change.
```

## P6e. §5.5, stability

OLD:
```
leaves λ* at 0.95 throughout; only $λ_{onset}$ moves modestly within the 0.85–0.95 window. The primary driver of cascade magnitude is density, but the primary driver of cascade *onset* is λ itself.
```
NEW:
```
leaves λ* at 0.95 throughout under the default assignment rule; only $λ_{onset}$ moves modestly within the 0.85 to 0.95 window. The primary driver of cascade magnitude is density; cascade *onset* depends on λ and on how the self-funded share is spread across funds (§5.7).
```

## P6f. §5.5.1, density at δ = 0.15

OLD:
```
confirms the same invariance reported in §5.4:
```
NEW:
```
confirms the same default-rule invariance reported in §5.4:
```

## P7. New §5.7 (after Figure 4)

OLD:
```
![Figure 4: Synthetic LPPLS illustration. Solid: full law; dashed: envelope with C = 0. Horizontal axis is the synthetic coordinate t/t_c. No empirical fit. No t_c prediction.](fig4_lppls_illustration.png)
```
NEW:
```
![Figure 4: Synthetic LPPLS illustration. Solid: full law; dashed: envelope with C = 0. Horizontal axis is the synthetic coordinate t/t_c. No empirical fit. No t_c prediction.](fig4_lppls_illustration.png)

### 5.7 Sensitivity to the self-funding assignment rule (new in v2.2)

The network builder (§3.1) sets λ by flagging protection edges as self-funded, largest first, until their cumulative weight reaches λ. Nothing in the data motivates that order; which positions a bank finances is exactly what is not disclosed. We re-ran the sweep under four assignment rules, holding every other parameter at its default: largest edges first (the v2.1 default), edges in random order, whole funds in random order (all of a fund's edges at once), and smallest edges first. Each row uses 1,000 networks per λ value on the 0.05 grid, at three seeds.

| Assignment rule | $λ_{onset}$ (seeds 42 / 123 / 2026) | Largest adjacent jump at | μ(0) | μ(1) |
|---|---|---|---|---|
| Largest first (v2.1 default) | 0.90 / 0.95 / 0.95 | 0.95 (all seeds) | 0.09 | 0.29 |
| Random edges | 0.60 / 0.60 / 0.60 | 0.90 to 0.95 | 0.09 | 0.29 |
| Whole funds | 0.35 / 0.30 / 0.30 | 0.45 to 0.95 | 0.09 | 0.29 |
| Smallest first | 0.05 / 0.10 / 0.10 | 0.00 (first interval) | 0.09 | 0.29 |

*Table 3. Transition location under four self-funding assignment rules. $λ_{onset}$ is the first λ at which mean cascade size exceeds the λ = 0 mean by two standard deviations; the jump column is the left edge of the largest adjacent increase. μ(0) and μ(1) are mean cascade size at λ = 0 and 1, averaged over the three seeds. Default parameters, 1,000 runs per λ, seeds 42, 123 and 2026. Source: `verify_flag_order.py --n-runs 1000`; results in `results/v2.2/`.*

The end points do not move. With no self-funding, or with all of it, the four rules build the same network, and mean cascade size is 0.09 and 0.29 in every case. What moves is the path between them. The cascade engine's rescue rule (§3.2) explains the order: a fund whose credit line is called survives if another bank that is not itself distressed holds a line to it that is not self-funded. Largest-first assignment leaves most funds a small independent line until λ is close to 1; smallest-first removes those lines first; the random and whole-fund rules sit between. Under whole-fund assignment the curve rises in steps and has no single sharp jump, which is why its jump column varies by seed.

The quantity that decides onset under all four rules is the share of protection held by funds with no independent line left, and λ alone does not determine it. No fixed λ is therefore a safe supervisory edge: the v2.1 limit of λ ≤ 0.30 sits above the onset under smallest-first assignment and at the onset under whole-fund assignment. The disclosure that would place a bank on the phase diagram has to cover how self-funding is spread across sellers, not only its total (§7.3).
```

## P8a. §7.1, disclosure ask

OLD:
```
Requiring banks to disclose λ in Pillar 3 reports (even as a range, even annually) would give regulators the information needed to place each institution on the phase diagram. Banks near λ* would face scrutiny
```
NEW:
```
Requiring banks to disclose λ in Pillar 3 reports (even as a range, even annually), together with the share of protection from sellers that have no funding line outside the bank's group, would give regulators the information needed to place each institution on the phase diagram; §5.7 shows that λ alone does not. Banks near the transition would face scrutiny
```

## P8b. §7.1, size of ask

OLD:
```
We are proposing that one ratio be reported.
```
NEW:
```
We are proposing that two ratios be reported.
```

## P8c. §7.3, rewritten

OLD:
```
The simulation places both threshold measures, $λ_{onset}$ and λ*, in the 0.85–0.95 range across every parameter combination tested
```
NEW:
```
v2.1 argued that both threshold measures, $λ_{onset}$ and λ*, sat in the 0.85 to 0.95 range across every parameter combination tested, and proposed a supervisory limit of λ ≤ 0.30. Both statements held only under the default assignment rule. §5.7 shows onset at 0.60, 0.30 to 0.35, and 0.05 to 0.10 under three other rules, so v2.2 withdraws the λ ≤ 0.30 limit and the claim that the transition location is a stable target for supervision.

What does not depend on the assignment rule is the mechanism: cascades start when protection sellers lose their last funding line from outside the originating bank's group. A threshold built on that quantity is the defensible one. We propose two supervisory expectations: that banks report, alongside λ, the share of their protection provided by sellers with no committed funding line from outside the group; and that any seller above a set share of a bank's protection keeps at least one such line. Density still matters for severity: a denser network produces larger failures once the transition is crossed (§5.4), which argues for setting both expectations conservatively.

The simulation does not calibrate either expectation. The four assignment rules are bounding cases, and real SRT networks have features (geographic fragmentation, cross-border regulatory arbitrage, correlated reference portfolios) that our random graph does not capture.
```

## P9. §7.4, limit reference

OLD:
```
The paper's recommendation for a conservative supervisory limit of lambda at or below 0.30 becomes more urgent if the capital floor itself is lower.
```
NEW:
```
The case for reporting λ together with seller funding independence (§7.3) becomes more urgent if the capital floor itself is lower.
```

## P10a. §8, topology limitation

OLD:
```
The density sweep in §5.4 remains our best parametric test: lambda* stays at 0.95 across every density we tested.
```
NEW:
```
The density sweep in §5.4 remains our best parametric test: under the default assignment rule, lambda* stays at 0.95 across every density we tested.
```

## P10b. §8, new limitation (before LPPLS)

OLD:
```
**LPPLS is illustrative.**
```
NEW:
```
**The self-funding assignment rule is unobserved (new in v2.2).** Which protection positions a bank finances decides where the transition starts (§5.7), and no public data shows it. The four rules tested are bounding cases, not estimates. The rescue rule that produces the dependence is itself a modeling assumption: a called fund survives if any non-distressed bank holds an independent line to it, with no limit on how much that line can absorb.

**LPPLS is illustrative.**
```

## P11a. §9, transition location

OLD:
```
The transition sits in the same place across every structural parameter we tested. $λ_{onset}$ (first departure from baseline) ranges 0.85–0.95; λ* (the cliff) sits at 0.95. Network density does not shift this zone, but it does scale the severity of the cascade beyond it, from 18% of the network failing at low density to 61% at high density.
```
NEW:
```
Under the default assignment rule, the transition sits in the same place across every structural parameter we tested: $λ_{onset}$ at 0.85 to 0.95 and the jump between 0.95 and 1.0. Network density does not shift this zone, but it scales the severity of the cascade beyond it, from 18% of the network failing at low density to 61% at high density. The assignment rule does shift the zone: onset falls to 0.05 to 0.10 when the smallest positions are self-funded first (§5.7). What holds under every rule is the mechanism: cascades start when sellers lose their last independent funding line.
```

## P11b. §9, aggregate λ

OLD:
```
place the market-wide average at roughly 0.26, well below the critical zone,
```
NEW:
```
place the market-wide average at roughly 0.26, well below the default-rule critical zone though above the smallest-first onset,
```

## P11c. §9, closing

OLD:
```
One number would tell us. Lambda is already sitting in bank risk systems, computable from credit facility records and SRT counterparty lists.
```
NEW:
```
Two numbers would tell us: λ and the share of protection from sellers with no independent funding line. Both are already sitting in bank risk systems, computable from credit facility records and SRT counterparty lists.
```

## P13a. §2.4, aggregate λ vs critical zone

OLD:
```
well below the critical zone at 0.85 to 0.95.
```
NEW:
```
well below the critical zone at 0.85 to 0.95 under the default assignment rule, though above the onset under smallest-first assignment (§5.7).
```

## P13b. §2.4, tail paragraph

OLD:
```
That estimate is reassuring at the market-wide level but does not address the tail.
```
NEW:
```
That estimate is reassuring at the market-wide level only under the default assignment rule, and it does not address the tail.
```

## P13c. §5.4, diversification paragraph

OLD:
```
but they do not shift where the cliff sits and they make the cliff itself much steeper.
```
NEW:
```
but under the default rule they do not shift where the cliff sits, and they make the cliff itself much steeper.
```

## P13d. §7.1 heading

OLD:
```
### 7.1 The one number that matters
```
NEW:
```
### 7.1 The two numbers that matter
```

## P13e. §7.2, κ result

OLD:
```
the transition sits in the same zone across κ ∈ [0.40, 0.98]
```
NEW:
```
under the default assignment rule the transition sits in the same zone across κ ∈ [0.40, 0.98]
```

## P12. Glossary, density

OLD:
```
In the model, d controls cascade magnitude at high λ but does not shift the transition location.
```
NEW:
```
In the model, d controls cascade magnitude at high λ but, under the default assignment rule, does not shift the transition location.
```
