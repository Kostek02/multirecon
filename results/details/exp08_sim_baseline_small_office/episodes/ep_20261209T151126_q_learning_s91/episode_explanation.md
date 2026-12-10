# Episode explanation: ep_20261209T151126_q_learning_s91

- **Strategy:** q_learning
- **Scenario:** small_office
- **Backend:** stochastic_fixture

## Summary

Episode ended after 30 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 28.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 29, 30]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.2725 runner_up=54.239
- Step 2: service_scan(dmz) — Q margin=30.0232 runner_up=6.5179
- Step 3: pivot(jump01) — Q margin=80.7637 runner_up=1.8908
- Step 4: service_scan(user_lan) — Q margin=54.4802 runner_up=3.32
- Step 5: service_scan(user_lan) — Q margin=2.6813 runner_up=0.0
- Step 6: host_discovery(user_lan) — Q margin=0.9 runner_up=0.0
- Step 7: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(user_lan) — Q margin=0.0 runner_up=0.0
- Step 12: pivot(files01) — Q margin=0.0 runner_up=0.0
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
- Step 28: host_discovery(server_lan) — Q margin=0.0 runner_up=0.0
- Step 29: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 30: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock user_lan.

## Metrics

- Regret vs oracle: **24** steps
- Exploitation success: **False**
- Oracle alignment score: **0.2**
