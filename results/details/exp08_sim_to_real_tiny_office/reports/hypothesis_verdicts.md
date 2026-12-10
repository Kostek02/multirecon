# Hypothesis verdicts — exp08_sim_to_real_tiny_office

Auto-evaluated against `confirmatory_v3_0_0.yaml` thresholds.
Learner pairwise tests exclude `human`/`oracle` (n=1).

## H1
**Claim:** Informed recon achieves higher mission sufficiency than no-recon
**Verdict:** `fail`
**Rationale:** no_recon critical=1 >= best recon 1.0

## H2
**Claim:** Strategies differ in regret and info gain at matched coverage
**Verdict:** `descriptive`
**Rationale:** identical_outcomes: all groups share one value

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
**Verdict:** `descriptive`
**Rationale:** identical_outcomes: all groups share one value

## H7
**Claim:** IDRF unlock sequencing differs across paradigms at matched sufficiency
**Verdict:** `descriptive`
**Rationale:** identical_outcomes: all groups share one value

## H8
**Claim:** Offline-trained RL deploys on live docker-compose of same topology
**Verdict:** `pass`
**Rationale:** Offline–live critical coverage Δ max=0.020 ≤ 0.15 tolerance

## Threats to validity

- Human/oracle is scripted expert path, not sampled population
- Stochastic tier requires n≥30 for confirmatory inferential claims
