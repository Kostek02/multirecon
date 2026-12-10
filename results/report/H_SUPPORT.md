# Hypothesis support — confirmatory freeze (extent)

Arms: [`ARMS.md`](ARMS.md). Figures/tables: [`REPORT_ASSETS.md`](REPORT_ASSETS.md).  
H5 confirmatory primary = `steps_after_critical` ([`h5_stopping.md`](h5_stopping.md)); older `steps_after_sufficiency` auto-fails were metric misbind.

| Id | Claim (intent) | Support | Extent / caveat |
| --- | --- | --- | --- |
| **H1** | Informed recon > no_recon on sufficiency | **Supported** | no_recon crit=0; heuristic=1.0; Q=0.70 on tiny. Floor established. Q weak ≠ H1 fail. |
| **H2** | Strategies differ in gated efficiency | **Supported** (×5 constructs) | Significant Cliff’s δ≥0.33 learner pairs on all EXP05. DQN usually cheaper when coverage holds (e.g. budget: steps 4.6 vs heur 10.2). |
| **H3** | Tabular less stable | **Descriptive support** | Q collapses on apex (crit=0) and weak on deep/IDRF; no confirmatory p-claim. |
| **H4** | Encoding affects what RL can learn (2×2) | **Supported (synthesis)** | DQN crit 0.00→0.71 obs_v1→v2; Q 0.53→0.00; heuristic flat 0.94. Representation load-bearing for *learners*; not “encoding > everything forever.” |
| **H5** | Paradigms differ in post-critical stopping / VoI | **Supported on designed endpoint** | stopping_voi: heur sac **6.72**, 100% budget_exhaust; DQN sac **2.71**, 94% voluntary stop. Doctrine R1 = catalogue-complete ≠ critical-stop. Ignore empty `steps_after_sufficiency` auto-fail. |
| **H7** | IDRF unlock sequencing differs | **Supported** | IDRF v2: significant δ (e.g. dqn vs heur −0.85); Q poor (crit 0.30). |
| **H8** | Offline sim → live Docker (same topology) within Δcrit≤0.15 | **Mostly supported** | Tiny: all Δcrit≤0.02; Q steps explode (7→46). Small: DQN/heur pass; Q \|Δcrit\|=0.21 → **partial** under strict tolerance; live steps stable. |
| **RQ5** | Enterprise descriptive | **Reported** | DQN≈heur crit ~0.72; Q dead. No superiority claim. |

## Title alignment (“optimising recon strategies… with RL”)

What MRF **does** support for the title:

1. Recon policies can be compared on mission sufficiency + action-count cost (instrument works).  
2. Learned policies (esp. DQN) can **cut cost / post-critical tail** vs catalogue doctrine when coverage is matched (H2/H5).  
3. Offline-trained policies + real nmap encoding **deploy on live compose** with coverage parity (H8) — greybox sketch.  
4. Encoding is part of making that optimisation work (H4) — supporting, not the climax.

What it **does not** support: “RL always beats heuristic on coverage”; “human study”; “IDS/stealth”; ops-ready APT.
