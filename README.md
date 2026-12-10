# MultiRecon

**Status:** v1.0.0 confirmatory freeze — maintained for bugfixes / docs.

MultiRecon (MRF) is a **reconnaissance-strategy MDP benchmark**: shared environment, logging, and metrics so policies can be compared fairly on attacker-side recon only.

You pick a strategy; the environment runs host discovery, service scan, subnet discovery, pivot, and stop against offline Nmap fixtures or live Docker+Nmap. Cost is **action count** (plus redundancy). There is no exploit, privilege-escalation, or IDS endpoint — live H8 checks **same-topology parity**, not operational stealth.

## Strategies

| Arm | Role |
| --- | --- |
| `no_recon` | Floor — stop without scanning |
| `heuristic` | Catalogue / doctrine baseline |
| `q_learning` | Tabular RL (frozen checkpoint at eval) |
| `dqn` | Deep RL (frozen checkpoint at eval) |
| **oracle** | Scripted expert path (machine id `human`, n=1, out of pairwise tests) |

Confirmatory eval uses `training.policy: never` and checkpoints under `tests/fixtures/checkpoints/`.

## Install

Python **3.10+**.

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
pip install -e ".[dev,plots,rl]"
./mrf.sh verify-full               # Windows: .\mrf.ps1 verify-full
```

Optional:

```bash
pip install -e ".[torch]"   # DQN
# Live H8 only: Docker Engine + Nmap on PATH
```

## Quick start

```bash
mrf-run campaign experiments/dissertation/EXP01_Reconnaissance_Foundations/campaign.yaml
```

Rebuild the claim pack / body figures (after runs):

```bash
python -m mrf.report.fact_pack
python -m mrf.report.thesis_figures
```

Freeze index: offline **n=100**, live Docker H8 **n=30** — [`experiments/dissertation/CONFIRMATORY_FREEZE.md`](experiments/dissertation/CONFIRMATORY_FREEZE.md).

## Documentation

| | |
| --- | --- |
| Operator guide | [`docs/CONFIGURATION.md`](docs/CONFIGURATION.md) |
| Architecture | [`docs/architecture.md`](docs/architecture.md) |
| Strategies | [`docs/strategies.md`](docs/strategies.md) |
| Campaign names | [`experiments/dissertation/NAMES.md`](experiments/dissertation/NAMES.md) |
| Claim pack | [`results/report/`](results/report/) (`STATS.md`, `NUMBERS.md`, …) |
| Research run | [`results/details/`](results/details/) |

Cite evaluation numbers only from `results/report/` + `results/details/`.

## Licence

MIT — see [`LICENCE`](LICENCE).
