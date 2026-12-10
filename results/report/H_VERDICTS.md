# Hypothesis verdicts — confirmatory fact pack

Primary ownership only. Ignore auto-`H8 pass` noise on non–live-Docker campaigns.
Generated from `results/details/` (live small status: `complete`).

## H1 — Foundations
- **Primary:** `exp01_reconnaissance_foundations`
- **Claim:** Informed recon achieves higher mission sufficiency than no-recon
- **Verdict:** `pass`
- **Rationale:** no_recon floor confirmed (critical=0.0)

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.9825 | 0.9825 | 1.5925 | 5.7 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.7000 [0.6100, 0.7900] | 0.8775 | 0.8125 | 1.2818 | 20.2 | 2.5 | 0.7000 |

## H2 — Construct suite (EXP05 ×5)

- `Budget pressure` (`exp05_constructs_budget_pressure`): **pass** — 3 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-1.00), dqn vs q_learning (δ=-0.35), heuristic vs q_learning (δ=0.93)
- `False positives` (`exp05_constructs_false_positives`): **pass** — 3 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-0.84), dqn vs q_learning (δ=-0.72), heuristic vs q_learning (δ=0.67)
- `Sparse observation` (`exp05_constructs_sparse_observation`): **pass** — 2 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs q_learning (δ=0.52), heuristic vs q_learning (δ=0.71)
- `Stopping / VoI` (`exp05_constructs_stopping_voi`): **pass** — 3 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-0.91), dqn vs q_learning (δ=-0.62), heuristic vs q_learning (δ=0.83)
- `IDRF v2` (`exp05_constructs_information_dependency`): **pass** — 3 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-0.79), dqn vs q_learning (δ=-1.00), heuristic vs q_learning (δ=-0.53)

### Budget pressure (representative descriptive)

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 0.9900 [0.9700, 1.0000] | 0.9950 | 0.8625 | 1.8758 | 4.6 | 0.9 | 0.4600 |
| heuristic | 100 | 0.8300 [0.7500, 0.9000] | 0.8775 | 0.6375 | 0.6834 | 10.2 | 5.6 | 0.0000 |
| oracle | 1 | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 | 2.2500 | 4.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.9500 [0.9100, 0.9900] | 0.9650 | 0.8375 | 1.5080 | 6.3 | 2.6 | 0.4600 |

## H4 — Observation encoding × algorithm (EXP04 2×2)
- **Primary:** `exp04_deep_encoder_iv_obs_v1` × `exp04_deep_encoder_iv_obs_v2`
- **Campaign auto-verdict:** `exploratory` (cross-campaign synthesis required)
- See `h4_factorial.md`.

## H5 — Post-critical stopping / VoI
- **Primary:** `exp05_constructs_stopping_voi`
- **Claim:** Decision paradigms differ in post-sufficiency stopping behaviour
- **Verdict:** `pass`
- **Rationale:** doctrine post-critical over-scan supported (heuristic mean=6.72>1; 1 significant pair(s): dqn vs heuristic (δ=-0.89))
- **Endpoint:** confirmatory primary = `steps_after_critical` (R1 catalogue over-scan). `steps_after_sufficiency` is secondary — doctrine often never voluntary-stops. See [`h5_stopping.md`](h5_stopping.md).

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 0.9960 | 0.8120 | 1.5348 | 6.8 | 2.7 | 0.3000 |
| heuristic | 100 | 1.0000 [1.0000, 1.0000] | 0.7860 | 0.6700 | 0.7360 | 11.3 | 6.7 | 0.5000 |
| oracle | 1 | 1.0000 [1.0000, 1.0000] | 0.8000 | 0.8000 | 2.2500 | 4.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.9400 [0.8900, 0.9800] | 0.9060 | 0.8660 | 1.1512 | 9.2 | 5.4 | 0.8200 |

## H7 — IDRF unlock sequencing
- **Primary:** `exp05_constructs_information_dependency`
- **Claim:** IDRF unlock sequencing differs across paradigms at matched sufficiency
- **Verdict:** `pass`
- **Rationale:** 2 learner pairwise effect(s) with Cliff's δ ≥ 0.33: dqn vs heuristic (δ=-0.85), heuristic vs q_learning (δ=0.80)

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 1.0000 [1.0000, 1.0000] | 1.0000 | 0.9769 | 3.9785 | 9.1 | 2.8 | 1.0000 |
| heuristic | 100 | 0.9100 [0.8500, 0.9600] | 0.9700 | 0.8244 | 2.3434 | 14.8 | 5.0 | 0.3800 |
| oracle | 1 | 1.0000 [1.0000, 1.0000] | 0.9375 | 0.9375 | 5.5000 | 6.0 | 1.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.3000 [0.2100, 0.3900] | 0.7575 | 0.5794 | 1.1523 | 21.9 | 11.6 | 0.0000 |

## H8 — Offline simulation vs live Docker
- **Primary:** offline sim baselines + live Docker tiny/small (same topology)
- See `h8_parity.md` (tiny + small complete). Display names: [`NAMING.md`](NAMING.md).

## RQ5 — Enterprise scale (descriptive)
- **Primary:** `exp07_enterprise_scale`

| Strategy | Runs | Critical [95% CI] | Host | Service | Facts/Action | Steps | Steps+Crit | Success |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| dqn | 100 | 0.7175 [0.7000, 0.7325] | 0.6852 | 1.0000 | 3.9308 | 17.9 | 0.0 | 1.0000 |
| heuristic | 100 | 0.7200 [0.6950, 0.7400] | 0.6310 | 1.0000 | 2.6914 | 23.7 | 0.0 | 0.9900 |
| oracle | 1 | 0.7500 [0.7500, 0.7500] | 0.6458 | 1.0000 | 6.8000 | 10.0 | 0.0 | 1.0000 |
| no_recon | 100 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 | 0.0000 | 1.0 | 0.0 | 0.0000 |
| q_learning | 100 | 0.0000 [0.0000, 0.0000] | 0.1250 | 1.0000 | 0.2563 | 43.0 | 0.0 | 0.0000 |
