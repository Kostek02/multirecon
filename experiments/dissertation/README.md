# Evaluation-freeze campaigns

Campaign YAMLs for the locked freeze (EXP01, EXP04–05, EXP07–08).  
Protocol: `experiments/protocols/confirmatory_v3_0_0.yaml`.

## Quick example

```bash
mrf-run campaign experiments/dissertation/EXP01_Reconnaissance_Foundations/campaign.yaml
```

Offline fixture mode is the default. Live Docker H8 campaigns (EXP08) need Docker + Nmap.

Frozen checkpoints: `tests/fixtures/checkpoints/`.  
Index: [`CONFIRMATORY_FREEZE.md`](CONFIRMATORY_FREEZE.md) · Labels: [`NAMES.md`](NAMES.md).

See the root [README.md](../../README.md) for setup (`./mrf.sh verify-full`).
