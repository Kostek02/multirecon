# H5 — stopping / VoI (measurement lock)

**Campaign:** `exp05_constructs_stopping_voi` (n=100 offline; `human`/`oracle` n=1 descriptive).  
**Claim (locked):** Decision paradigms differ in post-sufficiency stopping behaviour.  
**Confirmatory primary endpoint:** `steps_after_critical` — actions after first critical-fact hit.  
**Secondary (descriptive):** `steps_after_sufficiency`, `voluntary_stop_rate`, `marginal_voi_at_stop`.

## Why not `steps_after_sufficiency` alone

R1 catalogue doctrine does **not** voluntary-stop when mission sufficiency is reached; it exhausts the scan catalogue / budget. On this campaign:

| Strategy | Crit mean | Steps mean | `steps_after_critical` | `steps_after_sufficiency` | Voluntary stop |
| --- | ---: | ---: | ---: | ---: | ---: |
| dqn | 1.00 | 6.85 | **2.71** | 0.00 | 0.94 |
| heuristic | 1.00 | 11.30 | **6.72** | 0.00 | **0.00** |
| q_learning | 0.94 | 9.15 | **5.45** | 0.00 | 0.10 |
| oracle (`human`) | 1.00 | 4.00 | 1.00 | 0.00 | 1.00 |
| no_recon | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 |

Heuristic `steps_after_sufficiency` = 0 is **expected** under budget-exhaust doctrine, not evidence against over-scan. The designed contrast is the **post-critical catalogue tail** (heuristic 6.72 vs DQN 2.71) while both hold critical coverage ≈1.0.

## Inferential (primary)

Source: `metrics/analysis_steps_after_critical.json`. α=0.05; BH on learner pairs; `human` excluded from MWU.

| Pair | Cliff’s δ | p (raw) | p (BH) | Sig |
| --- | ---: | ---: | ---: | --- |
| dqn vs heuristic | **−0.886** | 2.24×10⁻²⁸ | 6.73×10⁻²⁸ | yes |
| dqn vs q_learning | −0.655 | 9.90×10⁻¹⁶ | 1.48×10⁻¹⁵ | yes |
| heuristic vs q_learning | +0.307 | 5.12×10⁻⁵ | 5.12×10⁻⁵ | yes (δ &lt; 0.33 gate) |

KW H on `steps_after_critical` is NaN here (`no_recon` gated n=0 + ties) — **KW undefined for H5**; use BH-MWU + |δ|≥0.33 vs heuristic with heuristic mean &gt; 1.

**Auto-verdict:** `pass` — doctrine post-critical over-scan supported (heuristic mean=6.72; dqn vs heuristic δ=−0.89).

## Interpretation

- H5 supports **opportunity-cost / VoI** of continuing after critical knowledge, not “learned sufficiency classifier.”
- Doctrine R1 = catalogue-complete ≠ critical-stop; RL (esp. DQN) shortens the post-critical tail at matched coverage.
- Empty `steps_after_sufficiency` auto-fails from older metric bindings are **misbind** — ignore those for the confirmatory claim.

## Body assets

- Figure: `figures/exp05_constructs_stopping_voi/boxplot_steps_after_critical.png`
- Companion: `redundancy_curves.png`
- Index: [`REPORT_ASSETS.md`](REPORT_ASSETS.md), [`H_SUPPORT.md`](H_SUPPORT.md)
