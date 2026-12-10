# Hypothesis verdicts — exp07_enterprise_scale

Auto-evaluated against `confirmatory_v3_0_0.yaml` thresholds.
Learner pairwise tests exclude `human`/`oracle` (n=1).

## H1
**Claim:** Informed recon achieves higher mission sufficiency than no-recon
**Verdict:** `pass`
**Rationale:** no_recon floor confirmed (critical=0.0)

## H2
**Claim:** Strategies differ in regret and info gain at matched coverage
**Verdict:** `inconclusive`
**Rationale:** No learner pairwise effects ≥ 0.33 after BH correction (human excluded)

## H3
**Claim:** Tabular RL unstable vs heuristics and deep RL under stochastic obs
**Verdict:** `exploratory`
**Rationale:** Cross-campaign synthesis — see results/report/ factorial and variance tables

## H4
**Claim:** Observation encoding dominates learning algorithm
**Verdict:** `exploratory`
**Rationale:** Cross-campaign synthesis — see results/report/ factorial and variance tables

## H5
**Claim:** Decision paradigms differ in post-sufficiency stopping behaviour
**Verdict:** `fail`
**Rationale:** heuristic steps_after_critical mean=0.00 ≤ 1; doctrine over-scan not observed

## H7
**Claim:** IDRF unlock sequencing differs across paradigms at matched sufficiency
**Verdict:** `pass`
**Rationale:** 1 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-0.62)

## H8
**Claim:** Offline-trained RL deploys on live docker-compose of same topology
**Verdict:** `pass`
**Rationale:** Offline–live critical coverage Δ max=0.000 ≤ 0.15 tolerance

## Threats to validity

- Human/oracle is scripted expert path, not sampled population
- Stochastic tier requires n≥30 for confirmatory inferential claims
