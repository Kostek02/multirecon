# Report assets — confirmatory body pack

Rebuild: `python -m mrf.report.thesis_figures`  
Captions: [`FIGURE_CAPTIONS.md`](FIGURE_CAPTIONS.md)  
Naming: [`NAMING.md`](NAMING.md) · Arms: [`ARMS.md`](ARMS.md)  
Numbers: [`STATS.md`](STATS.md) · [`h5_stopping.md`](h5_stopping.md) · [`h8_parity.md`](h8_parity.md) · [`h4_factorial.md`](h4_factorial.md)

**Episode:** one seeded run of one strategy. Bars/boxes summarise **n episodes** (oracle alone is n=1).

---

## Body figures (exactly 5)

| Fig | Claim | File | 3-second point |
| --- | --- | --- | --- |
| 6.1 | H5 | `figures/thesis/fig_h5_steps_after_critical.png` | Doctrine long post-critical tail; DQN shorter |
| 6.2 | H2 | `figures/thesis/fig_h2_steps_across_constructs.png` | DQN fewer steps than heuristic across constructs |
| 6.3 | H4 | `figures/thesis/fig_h4_encoding_side_by_side.png` | Compact vs structured encoder flips learners |
| 6.4 | H8 | `figures/thesis/fig_h8_sim_vs_live_tiny.png` | Live Docker keeps coverage; Q cost blows up |
| 6.5 | Title / synthesis | `figures/thesis/fig_optimisation_coverage_vs_steps.png` | High coverage, low cost region |

H1 / H7 / RQ5 / live-small → **tables only**.

Do not write “Path A” or “confirmatory v3” in body prose — see [`NAMING.md`](NAMING.md).

---

## Body tables

| Table | Claim | Source |
| --- | --- | --- |
| T6.1 | H1 means + CI + n | exp01 descriptive |
| T6.2 | H2 Cliff’s δ (3 pairs × 5 constructs) | `STATS.md` |
| T6.3 | H5 mean sac + voluntary stop % | `h5_stopping.md` |
| T6.4 | H4 2×2 critical means | `h4_factorial.md` |
| T6.5 | H7 unlock latency + gated regret | `STATS.md` |
| T6.6–6.7 | H8 tiny + small Δcrit / steps | `h8_parity.md` |
| T6.8 | RQ5 descriptive | exp07 descriptive |

---

## Prose one-liners (evaluation spine)

- **H1:** no_recon critical mean 0.00 vs heuristic 1.00 vs Q 0.70 (n=100). Table only.
- **H2:** DQN cheaper than heuristic on all five constructs (Fig 6.2); δ in `STATS.md`.
- **H4:** Compact→structured: DQN 0.00→0.71; Q 0.53→0.00; heuristic 0.94 both.
- **H5:** Mean steps after critical: DQN 2.71, heuristic 6.72, Q 5.45, oracle 1; heuristic voluntary stop 0%.
- **H7:** Unlock latency δ(dqn,heur)=−0.85; Q crit 0.30 on IDRF. Table only.
- **H8:** Tiny live Δcrit≤0.02; Q steps 7.1→46. Small: DQN/heur pass; Q \|Δcrit\|=0.21 partial.
- **RQ5:** Apex descriptive — DQN≈heur crit ~0.72; Q dead. Table only.
