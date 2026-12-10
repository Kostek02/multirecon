# Episode explanation: ep_20261209T145502_q_learning_s58

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=0.00, service=0.40, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 6, 7, 8, 9, 10, 11, 12, 13]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.9508 runner_up=37.9305
- Step 2: host_discovery(dmz) — Q margin=23.0216 runner_up=3.3
- Step 3: host_discovery(dmz) — Q margin=3.654 runner_up=0.0
- Step 4: pivot(decoy01) — Q margin=3.3 runner_up=0.0
- Step 5: host_discovery(honeypot) — Q margin=0.0 runner_up=0.0
- Step 6: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3077**
