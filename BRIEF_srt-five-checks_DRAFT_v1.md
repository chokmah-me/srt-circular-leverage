<p class="hebrew-epigraph" dir="rtl" lang="he">אִם יִרְצֶה הַשֵּׁם</p>

<p class="hebrew-date" dir="rtl" lang="he">כ״ח כִּסְלֵו תשפ״ז</p>

# Five Checks for Circular Funding in Your SRT Program

**A practitioner brief for bank model-risk, SRT desk, and credit-fund risk teams**

Daniyel Yaacov Bilar, Chokmah LLC, chokmah-dyb@pm.me
ORCID: [0000-0002-9040-6914](https://orcid.org/0000-0002-9040-6914)

Draft v1, 8 December 2026. Derived from the research paper "Circular Leverage in Bank-NBFI Synthetic Risk Transfer Networks," v2.1 [5], and its simulation release [6].

---

## Summary

A synthetic risk transfer (SRT) moves credit risk off a bank's capital calculation only if the protection seller can pay when the reference pool loses money. That condition fails quietly when the bank, or its affiliates, also finance the seller. We call the financed share of protection $\lambda$: protection funded by the originating bank's own credit, divided by total protection notional. ECB transaction data put the euro-area market average near 0.26, and show banks are 57 to 66 percent more likely to sell SRTs to investors they also lend to [1]. The average says nothing about any one bank's program. In network simulations, cascade losses stay flat as $\lambda$ rises and then jump, but no single value of $\lambda$ marks the edge: depending on which positions are self-funded, the jump starts anywhere from 0.05 to 0.90. What predicts the jump in every variant is whether each protection seller keeps at least one funding line that does not come from the originating bank. This brief turns that result into five checks a risk team can run on its own books: compute your $\lambda$ and count each seller's independent funding, test the credit-line call channel, look for wrong-way sellers, measure reference-pool drift after transfer, and watch the upstream market signals that move before funding spreads do. Each check uses data the bank already holds or public prices. None needs a regulator to act first.

---

## 1. The loop

A bank keeps a pool of corporate loans on its balance sheet and buys protection on the junior tranches from a non-bank financial intermediary (NBFI): a private credit fund, hedge fund, or insurer. Supervisors accept a lower risk weight on the covered portion. Capital is freed and lent again.

The loop opens when the same bank extends a repo line, subscription facility, or back-leverage facility to the fund that sells it protection. Under stress, the reference pool takes losses, the fund must pay, and the fund's ability to pay depends on credit the bank itself supplies. If the bank is also under pressure, it tightens or calls those lines. The fund fails, the protection fails, the capital relief disappears, and the bank's capital ratio falls at the moment it can least absorb the fall. Nothing in this chain requires misconduct. It can form from ordinary prime-brokerage business that the SRT desk and the credit committee never compare.

Define, for one bank's program:

$$\lambda = \frac{\text{protection notional funded by credit from the originating bank or its affiliates}}{\text{total protection notional}}$$

At $\lambda = 0$ the sellers are independently funded and the transfer is what it says. At $\lambda = 1$ the bank is insuring itself through fund-shaped intermediaries.

## 2. What the evidence shows, and what it does not

Osberghaus and Schepens [1] matched SRT transactions in the ECB's AnaCredit register against bank lending to SRT investors. Three of their findings bear on risk teams. Banks are 57 to 66 percent more likely to sell an SRT to an investor they also lend to. Roughly 26 percent of SRT funding may trace back to bank credit. And after a loan's risk is transferred, banks update its internal probability of default (PD) less often, by 12 to 25 percent on average and by up to 35 percent when the whole exposure to a borrower is transferred.

Supervisors see the same loop at system scale. The Bank for International Settlements (BIS) describes credit risk that leaves banks through SRTs and returns when other banks finance the buyers [2]. The Basel Committee on Banking Supervision (BCBS) reports that data on SRT financing is scarce [3]. The Financial Stability Board (FSB) counts about $220 billion of drawn and undrawn bank lines to private credit funds in official data, with commercial estimates up to $500 billion [4].

The 0.26 figure is a market average. It does not place any bank. A program at the 95th percentile can sit far above the average, and no public dataset shows the distribution. Each originating bank can compute its own $\lambda$ from records it already keeps. Supervisors cannot yet do so from public filings.

## 3. What the simulation shows, and what it does not

The research paper [5] builds a directed network of banks and protection-selling funds, shocks the reference pools, and lets distressed banks call credit lines to the funds they finance. It runs 1,000 random networks at each value of $\lambda$ [6].

Cascade size does not rise smoothly with $\lambda$. It stays near its baseline over a wide range and then jumps. Above the jump, failures feed each other through the call channel, and diversification across sellers stops helping because the correlation comes from the shared funding, not from the loans.

Where the jump sits depends on a modeling choice: which protection positions are treated as self-funded first. A seeded rerun of the published simulation (80 networks per $\lambda$ step, 0.05 grid) put the onset at 0.90 when the largest positions are flagged first (cliff at 0.95, 0.99 on a finer grid), 0.65 when positions are flagged at random, 0.25 when whole funds are flagged one at a time, and 0.05 when the smallest positions are flagged first. An earlier check with different implementations of the random and per-fund rules found 0.55 and 0.70 [5]. No single $\lambda$ is the edge, and a program-level cap such as 0.30 is not safe by itself: two of the four rules start the jump at or below it.

The variants agree on the mechanism. In the model, a fund whose bank calls its line survives if it still has an independently funded line from another bank that is not itself in distress. Cascades start when sellers lose their last independent funding path. Largest-first flagging leaves most funds one small independent line until $\lambda$ is close to 1; smallest-first flagging strips those lines early. For a risk team, the program ratio is a summary; the count of sellers that would have no independent funding left if your bank pulled its lines is the number that predicts the jump. Check 1 measures both.

The model leaves out four things that matter to a real program: monitoring decay after transfer, adverse selection of transferred loans, lumpy reference pools such as data-centre debt, and any central-bank response. The first three would make outcomes worse than the simulation shows [5].

## 4. The five checks

### Check 1. Compute your own $\lambda$

**Question.** What share of the protection on your outstanding SRTs is funded by credit from your bank or its affiliates?

**How.** Take the list of protection sellers on every live SRT, with notional. Join it against every credit relationship your group has with those sellers and their funding vehicles: repo, prime brokerage margin, subscription lines, net asset value (NAV) facilities, back-leverage, and any facility booked at an affiliate. For funded structures, ask where the collateral account money came from. For unfunded structures, ask what credit the seller draws on to pay. Sum the protection notional you can trace to your own credit, and divide by total protection notional. Run it per transaction and per seller as well as for the whole program, because a low program average can hide one large self-funded position.

**Independence count.** For each seller, list its funding lines that do not come from your group, and ask whether they would hold in a sector-wide stress. Count the sellers, and the share of your protection, that would have no independent line left if your group cut its lines. In the simulation this count, not program $\lambda$, decides when cascades start.

**Red flag.** Any seller with a large share of your protection whose funding comes mostly or only from you. A low program $\lambda$ is not reassurance if your largest sellers are the ones you fund.

**Second-order variant.** Repeat the join against other banks' lending to your sellers where you can see it (syndicated facilities, public fund disclosures). This is the BIS "circle of risk" [2]: it does not raise your $\lambda$, but it tells you whether your seller's funding will hold when the whole sector is under stress at once.

### Check 2. Test the call channel

**Question.** If your bank tightened credit to its SRT sellers in a stress, would those sellers still pay?

**How.** Take your existing stress scenario for the reference pools. Add one step: in the same scenario, your bank reduces or reprices lines to private credit funds, as several banks did in 2026 when loan values fell [7]. Recompute each seller's capacity to pay after that tightening, then recompute your capital relief. Compare the capital ratio with and without the tightening step.

**Red flag.** A material gap between the two ratios. That gap is the loop, measured on your book. It also exposes an internal conflict: the credit function's correct response to stress (cut lines) and the SRT program's need (keep sellers funded) pull in opposite directions, and one named owner should make that decision in advance.

### Check 3. Look for wrong-way sellers and concentration

**Question.** Is any seller's ability to pay tied to the same losses it is protecting?

**How.** For each seller, record three things. First, whether it also holds equity or senior debt in the reference assets; in data-centre SRTs the typical buyer often does [8]. A seller that owns the protected asset loses money on both sides at once. Second, for unfunded protection, especially from insurers, the counterparty risk (can it pay), the dispute risk (will it contest the credit event), and the settlement risk (will it pay late). Third, each seller's share of your total protection.

**Red flag.** A seller that owns the reference asset; unfunded protection with no replacement clause on downgrade; any single seller above about 15 to 20 percent of your protection. The concentration figure is a general prudential rule of thumb, not a simulation result: in the model, concentration changed cascade size less than expected [5].

### Check 4. Measure reference-pool drift after transfer

**Question.** Is the transferred pool still being watched as closely as it was before the transfer?

**How.** Compare PD update frequency and rating-review cadence on transferred loans against comparable retained loans, before and after transfer. Then compare the capital charge of the retained book per unit of economic risk, before and after each SRT. Osberghaus and Schepens [1] found both effects in euro-area data: monitoring fell after transfer, and banks selected loans that were capital-expensive relative to their risk, which leaves the retained book riskier per unit of capital than before.

**Red flag.** Slower PD updates on transferred loans; a retained book whose risk per unit of capital rose after the SRT. Both raise the chance and size of the first-loss hit that starts the loop, and neither shows in the headline capital ratio.

### Check 5. Watch the upstream signals, not only funding spreads

**Question.** Which public signals move before the loop shows up in funding markets?

**How.** The research paper ranks six public metrics by how early they should move [5]. The ranking uses judgment-assigned weights, so read it as an order, not as thresholds. Readings as of Q3 2026:

| Order | Metric | Q3 2026 | Public source |
|---|---|---|---|
| 1 | Secondary pricing and redemption queues at private credit funds | Red | Business development company (BDC) prices; tender-offer filings |
| 2 | Dispersion of BDC share prices (15-name panel) | Amber | Daily closes; script in [6] |
| 3 | Payment-in-kind (PIK) share in BDC filings | Amber | SEC EDGAR 10-Q filings |
| 4 | Collateralized loan obligation (CLO) BB minus AAA spread | Red | Index and dealer CLO data |
| 5 | Index credit default swap (CDS) traded notional | Red | ISDA SwapsInfo |
| 6 | SOFR minus OIS spread | Green | FRED; New York Fed |

*Table 1. Six public signals in the order the research paper expects them to move, with Q3 2026 status under the paper's stated rules [5]. Status lines for metrics 2, 3 and 5 are pinned numeric rules; the others are judged. Readings are market snapshots, not model output.*

The secured overnight financing rate (SOFR) against the overnight index swap (OIS) rate is the traditional funding-stress gauge. It sits last because funding markets tighten after funds have already failed. Through Q3 2026, the upstream metrics showed stress while SOFR-OIS stayed green. That pattern is consistent with the predicted order; it does not separate an ordinary credit cycle from a pause before more stress [5].

**Red flag.** Upstream metrics red while your Check 1 $\lambda$ is high. Neither alone is decisive. Together they describe a program that depends on sellers whose funding is under pressure, in a market whose upstream prices show it.

## 5. Using the results

Checks 1 and 2 belong together. Check 1 gives the exposure; Check 2 gives its effect on capital. A program with low $\lambda$ and a small gap in Check 2 has evidence that its relief is real. A program with high $\lambda$ and a large gap has relief that disappears in the scenario it was meant to cover.

Write the failure conditions down before running the checks. Pick, in advance, the share of protection from sellers with no independent funding, the Check 2 capital gap, and the seller-concentration share at which the program would be resized or re-papered. Thresholds chosen after the numbers arrive tend to sit just above the numbers. A model-risk reviewer, a supervisor, or a board risk committee can rely on a threshold set before the data, and cannot rely on one set after it.

Three remedies follow from the mechanism. Cap self-funded protection per seller as well as per program, and require large sellers to keep at least one committed line from outside your group. Add replacement and collateral-top-up terms for sellers whose funding comes from you. Put the SRT desk and the counterparty-credit function under one stress owner, so the decision to cut lines in a downturn is made with the capital-relief cost in view.

## 6. Limits of this brief

The simulation network is a stylized random graph, not a calibrated map of any market. The jump location moves with the assumption about which positions are self-funded, with onset from 0.05 to 0.90; the rerun behind those figures is a thin Monte Carlo (80 networks per step), not the 1,000-run publication sweep; the research paper's text still states 0.95 as stable and proposes a 0.30 limit, and its own robustness logs do not support either as a fixed edge. The six-metric order rests on judgment-assigned weights. The empirical findings in Section 2 come from euro-area data and may differ for US programs, where SRT issuance has grown more recently. Nothing here assesses any specific bank.

## 7. About the author

Daniyel Yaacov Bilar is an independent researcher at Chokmah LLC. The research paper behind this brief, its simulation code (MIT license), and its robustness checks are public [5], [6]. He runs the five checks above as a fixed-fee audit for banks and credit funds, with failure conditions set before the run. Contact: chokmah-dyb@pm.me.

## AI Utilization Statement

This work was produced with AI assistance. The author used Claude Opus 5.5 for drafting this brief from the research paper and its robustness check. All substantive claims, analytical decisions, and final editorial judgments were made by the author. AI-generated content was reviewed and corrected by the author before inclusion. No AI system is listed as a co-author.

Affiliation: Chokmah LLC, Norwich, VT. Contact: chokmah-dyb@pm.me.

## References

[1] A. Osberghaus and G. Schepens, "Synthetic, but how much risk transfer?," *ECB Working Paper Series*, no. 3210, 2026. [Online]. Available: https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp3210~e2dc529b33.en.pdf

[2] Bank for International Settlements, "The rise and risks of synthetic risk transfers," *BIS Quarterly Review*, Mar. 2026. [Online]. Available: https://www.bis.org/publ/qtrpdf/r_qt2603c.htm

[3] Basel Committee on Banking Supervision, "Synthetic risk transfers," BCBS report d607, Feb. 2026. [Online]. Available: https://www.bis.org/bcbs/publ/d607.htm

[4] Financial Stability Board, "Report on Vulnerabilities in Private Credit," May 2026. [Online]. Available: https://www.fsb.org/uploads/P060526.pdf

[5] D. Y. Bilar, "Circular Leverage in Bank-NBFI Synthetic Risk Transfer Networks," v2.1, Zenodo, 2026. doi: 10.5281/zenodo.24743943. [Online]. Available: https://doi.org/10.5281/zenodo.24743943

[6] D. Y. Bilar, "Software simulation: Circular Leverage in Bank-NBFI SRT Networks," Zenodo, 2026. doi: 10.5281/zenodo.19651937. [Online]. Available: https://doi.org/10.5281/zenodo.19651937

[7] Troutman Pepper Locke, "Banks are pulling back: What private credit funds need to know now," Jul. 2026. [Online]. Available: https://www.troutman.com/insights/banks-are-pulling-back-what-private-credit-funds-need-to-know-now/

[8] Octus, "Investors warn data center SRTs function as asset gathering," 2026. [Online]. Available: https://octus.com/?p=43623
