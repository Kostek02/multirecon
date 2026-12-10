# Hypothesis verdicts — exp05_constructs_information_dependency

Auto-evaluated against `confirmatory_v3_0_0.yaml` thresholds.
Learner pairwise tests exclude `human`/`oracle` (n=1).

## H1
**Claim:** Informed recon achieves higher mission sufficiency than no-recon
**Verdict:** `pass`
**Rationale:** no_recon floor confirmed (critical=0.0)

## H2
**Claim:** Strategies differ in regret and info gain at matched coverage
**Verdict:** `pass`
**Rationale:** 3 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-0.79), dqn vs q_learning (δ=-1.00), heuristic vs q_learning (δ=-0.53)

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
**Verdict:** `pass`
**Rationale:** doctrine post-critical over-scan supported (heuristic mean=5.01>1; 2 significant pair(s): dqn vs heuristic (δ=-0.34), heuristic vs q_learning (δ=-0.78))

## H7
**Claim:** IDRF unlock sequencing differs across paradigms at matched sufficiency
**Verdict:** `pass`
**Rationale:** 2 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-0.85), heuristic vs q_learning (δ=0.80)

## H8
**Claim:** Offline-trained RL deploys on live docker-compose of same topology
**Verdict:** `pass`
**Rationale:** Offline–live critical coverage Δ max=0.000 ≤ 0.15 tolerance

## Threats to validity

- Human/oracle is scripted expert path, not sampled population
- Stochastic tier requires n≥30 for confirmatory inferential claims
