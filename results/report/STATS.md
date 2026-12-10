# STATS — citeable inferential excerpts (freeze)

Extracted from campaign `metrics/analysis_*.json` under the confirmatory freeze.  
Protocol: Kruskal–Wallis (omnibus where defined) → Mann–Whitney U with Benjamini–Hochberg → Cliff’s δ.  
`human`/`oracle` is n=1 and **excluded** from pairwise tests. Matched-coverage gate for H2 cost metrics: ≥0.95 critical.

Full tables live in `results/details/<id>/tables/`. This file is the citeable stats sheet.

## Conventions

| Symbol | Meaning |
| --- | --- |
| KW | Kruskal–Wallis H, α=0.05 |
| MWU | Mann–Whitney U, two-sided |
| BH | Benjamini–Hochberg on the learner pairwise family |
| δ | Cliff’s delta (signed; negative ⇒ left arm lower) |
| Gate | Confirmatory |δ| ≥ 0.33 on significant BH pairs (H2/H5/H7) |

---

## H1 — `critical_coverage` · `exp01_reconnaissance_foundations`

KW H=213.76, p=3.82×10⁻⁴⁷.

| Pair | δ | p_BH | Sig |
| --- | ---: | ---: | --- |
| heuristic vs no_recon | +1.00 | 1.06×10⁻⁴⁴ | yes |
| no_recon vs q_learning | −0.70 | 6.28×10⁻²⁵ | yes |
| heuristic vs q_learning | +0.30 | 3.14×10⁻⁹ | yes |

Means: heur=1.00, Q=0.70, no_recon=0.00 (n=100). Floor claim does not require Q=1.

---

## H2 — gated `step_count` (matched crit ≥0.95) · EXP05 ×5

| Construct | KW p | dqn vs heur δ | dqn vs Q δ | heur vs Q δ |
| --- | ---: | ---: | ---: | ---: |
| budget_pressure | 5.40×10⁻⁴⁰ | **−1.00** | −0.35 | +0.93 |
| false_positives | 9.91×10⁻³⁶ | **−0.84** | −0.72 | +0.67 |
| sparse_observation | 5.05×10⁻¹⁶ | −0.17† | +0.52 | +0.71 |
| stopping_voi | 6.81×10⁻⁴⁰ | **−0.91** | −0.62 | +0.83 |
| information_dependency | 4.10×10⁻²⁸ | **−0.79** | −1.00 | −0.53 |

† |δ|&lt;0.33 — still BH-significant; not counted as H2 effect-size gate pair.

Gated means (budget, illustrative): dqn steps 4.61, heur 10.0, Q 6.25.

---

## H5 — `steps_after_critical` · `exp05_constructs_stopping_voi`

See [`h5_stopping.md`](h5_stopping.md). **KW undefined** (NaN / empty gated no_recon). Cite BH-MWU:

| Pair | δ | p_BH |
| --- | ---: | ---: |
| dqn vs heuristic | **−0.886** | 6.73×10⁻²⁸ |
| dqn vs q_learning | −0.655 | 1.48×10⁻¹⁵ |
| heuristic vs q_learning | +0.307 | 5.12×10⁻⁵ |

Means: heur **6.72**, dqn **2.71**, Q **5.45**. Heur voluntary stop = 0.00 (budget exhaust).

---

## H7 — IDRF v2 · `exp05_constructs_information_dependency`

### `unlock_latency` (ungated descriptive families; cite pairwise)

| Pair | δ | p_BH | Sig |
| --- | ---: | ---: | --- |
| dqn vs heuristic | **−0.851** | 1.05×10⁻³⁰ | yes |
| heuristic vs q_learning | +0.797 | 1.39×10⁻²⁶ | yes |
| dqn vs q_learning | −0.001 | 0.987 | no |

Means: dqn 1.17, heur 2.15, Q 1.23.

### Gated `regret_vs_oracle_steps` (matched ≥0.95)

KW p=4.10×10⁻²⁸. δ: dqn–heur **−0.79**, dqn–Q **−1.00**, heur–Q **−0.53**.

---

## H4 / H3 / H8 / RQ5

| Id | Stats posture |
| --- | --- |
| H4 | Cross-campaign 2×2 synthesis — [`h4_factorial.md`](h4_factorial.md); per-cell auto = exploratory |
| H3 | Descriptive variance across constructs; no confirmatory p-claim |
| H8 | Paired Δcrit ≤0.15 — [`h8_parity.md`](h8_parity.md); not KW family |
| RQ5 | Descriptive only on `exp07_enterprise_scale` |

---

## Threats (cite once)

- Oracle arm is scripted BFS path, not a human sample.
- Matched-coverage conditioning changes effective n per arm (reported in analysis JSON `group_sizes`).
- Cost = action-count; not IDS / exposure.
