# Thesis figure captions (Word-ready)

Figures: `results/report/figures/thesis/`. Naming: [`NAMING.md`](../NAMING.md).  
Diamond = mean. Box centre line = median. **oracle** = scripted path (machine id `human`), n=1.  
**Episode** = one seeded run of one strategy.

## Fig 6.1 — H5 post-critical steps
**File:** `fig_h5_steps_after_critical.png`  
**Caption.** Per-episode steps after the first critical host is found on the stopping scenario (`stopping_voi`). Boxes show the interquartile range; diamonds mark means. DQN mean 2.71 (n=100) versus heuristic 6.72 (n=100) versus Q-learning 5.45 (n=94) versus oracle 1 (n=1). Heuristic doctrine continues the scan catalogue after critical knowledge; DQN shortens that tail.

## Fig 6.2 — H2 steps across constructs
**File:** `fig_h2_steps_across_constructs.png`  
**Caption.** Mean episode step count for dqn versus heuristic on the five evaluation-freeze constructs (budget, false positives, sparse, stopping, IDRF). Lower is cheaper. Means over offline episodes (n=100 per arm). Inferential Cliff’s δ and BH-adjusted tests for gated step count are in Table T6.2 / `STATS.md`.

## Fig 6.3 — H4 observation encoding
**File:** `fig_h4_encoding_side_by_side.png`  
**Caption.** Per-episode critical coverage on `deep_chain` under two observation encoders (n=100 episodes per cell). **Compact encoder** (`obs_v1`): catalogue flags plus global counts. **Structured encoder** (`obs_v2`): per-host services, critical flags, reachability, pivots, budget features. Violins show seed distributions; diamonds mark means. Encoding flips learner success (DQN 0.00 to 0.71; Q-learning 0.53 to 0.00); heuristic stays near 0.94 on both.

## Fig 6.4 — H8 offline simulation vs live Docker
**File:** `fig_h8_sim_vs_live_tiny.png`  
**Caption.** Same topology (`tiny_office`): offline simulation (n=100) versus live Docker compose with Nmap fixtures (n=30). Left: mean critical coverage (H8 primary; tolerance Δ ≤ 0.15). Right: mean step count (behaviour). Coverage stays near 1.0; Q-learning live cost rises from 7.1 to 46.0 steps. `small_office` parity is table-only (`h8_parity.md`). Cross-topology transfer is out of scope.

## Fig 6.5 — Optimisation snapshot
**File:** `fig_optimisation_coverage_vs_steps.png`  
**Caption.** Mean critical coverage versus mean step count on the stopping scenario (one point per arm). Desirable region is high coverage and low cost. DQN sits nearer that region than heuristic; oracle is the descriptive ceiling; no_recon has zero coverage.

## Glossary
- **Critical coverage** — fraction of mission-critical hosts discovered in an episode.  
- **Step count** — recon actions until stop or budget.  
- **Evaluation freeze** — locked campaign set under the preregistered protocol file `confirmatory_v3_0_0.yaml`.  
- Prefer “offline simulation vs live Docker (same topology)” over informal transfer shorthand.
