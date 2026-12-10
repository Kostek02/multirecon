# Report naming — display vs machine ids

Machine ids in YAML / checkpoints stay unchanged. **Thesis, figures, captions, slides use Display.**

## Arms

See [`ARMS.md`](ARMS.md). `human` → **oracle** (scripted; not a human study).

## Observation encoders (H4)

| Machine id | Display (figures) | What it is |
| --- | --- | --- |
| `obs_v1` | **Compact encoder** | Baseline vector: service-catalogue flags + host/service counts + reachable-subnet count. Small, lossy for deep chains. |
| `obs_v2` | **Structured encoder** | Per-host service bits, discovery/critical flags, subnet reachability, pivots, budget/step features. Default for most freeze runs. |
| `obs_v3` | *(not in body)* | Later encoder variant used in some Path-A checkpoints only — do not call it “protocol v3.” |

In captions you may write `obs_v1` / `obs_v2` once in parentheses after the display name.

## Offline vs live (H8)

| Old jargon | Display | Meaning |
| --- | --- | --- |
| Path A | **Avoid in prose** | Internal shorthand only. |
| Path A live / sim-to-real | **Live Docker** (same topology) | Policies trained offline; evaluated on docker-compose of the **same** scenario with real Nmap fixtures. |
| Path A baseline / offline sim | **Offline simulation** | Same topology and checkpoints; simulated observations. |
| Path B / H6 | **Out of scope** | Cross-topology / zero-shot transfer — not claimed in this dissertation. |

H8 claim in one line: offline-trained policies keep critical coverage within Δ ≤ 0.15 on live Docker of the same topology.

## Protocol / freeze wording

| Machine / file | Display |
| --- | --- |
| `confirmatory_v3_0_0.yaml` | **Preregistered evaluation protocol** (or “freeze protocol”). Do not say “confirmatory v3” in the report body. |
| Confirmatory freeze / FREEZE_CAMPAIGNS | **Evaluation freeze** — the locked set of 13 campaigns. |
| Scenario `*_v1` / `*_v2` (e.g. IDRF v2) | Keep scenario version when it denotes a **topology revision** (IDRF v2 = two unlocks). Explain once; not the same as encoder `obs_v2`. |

## Constructs (H2 figure labels)

| Machine campaign / scenario | Short axis label |
| --- | --- |
| budget_pressure | Budget |
| false_positives | False positives |
| sparse_observation | Sparse |
| stopping_voi | Stopping |
| information_dependency (IDRF v2) | IDRF |

## Metrics (define once in evaluation prose)

| Metric | Plain meaning |
| --- | --- |
| Critical coverage | Fraction of mission-critical hosts discovered in an episode |
| Step count | Number of recon actions until stop or budget |
| Steps after critical | Actions after the first critical host is found |
| Episode / seed | One seeded run of one strategy |
