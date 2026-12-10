# Strategy arms — report labels

Machine `strategy` ids in YAML / `metrics.json` stay unchanged. **In the thesis, slides, and figure axes use the Display column.**  
Encoders / offline–live wording: [`NAMING.md`](NAMING.md).

| Machine id | Display | What it actually is | Inferential? |
| --- | --- | --- | --- |
| `no_recon` | no_recon | Stop / no scan — sufficiency floor | Yes (H1) |
| `heuristic` | heuristic | Doctrine rule policy R1–R7 (`strategy/heuristic.py`). **Not BFS.** Stops when service *catalogue* is complete (R1), not when critical is found. | Yes |
| `human` | **oracle** | n=1 **scripted** path = benchmark oracle (BFS-derived). Code: `mrf/benchmark/oracle.py`. **Not a human-subjects study.** | **No** — descriptive ceiling only |
| `q_learning` | q_learning | Tabular RL, frozen checkpoint | Yes |
| `dqn` | dqn | Deep RL, frozen checkpoint | Yes |

**Oracle vs heuristic:** oracle minimises steps to mission (stop after critical where designed). Heuristic maximises catalogue completeness → post-critical overscan on `stopping_voi`. That contrast *is* H5.

**Regret** = extra steps vs that oracle path (`regret_vs_oracle_steps`), not vs “a person.”
