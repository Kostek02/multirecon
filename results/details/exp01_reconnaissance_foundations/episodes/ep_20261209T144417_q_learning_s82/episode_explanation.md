# Episode explanation: ep_20261209T144417_q_learning_s82

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 48 steps (critical=0.00, service=0.50, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=10.1056 runner_up=75.8791
- Step 2: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 3: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 4: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 5: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 6: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 15: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 17: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 18: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 19: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 20: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 21: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 22: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 23: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 24: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 25: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 26: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 27: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 28: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 29: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 30: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 31: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 32: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 33: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 34: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 35: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 36: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 37: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 38: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 39: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 40: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 41: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 42: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 43: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 44: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 45: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 46: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 47: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 48: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **44** steps
- Exploitation success: **False**
- Oracle alignment score: **0.0833**
