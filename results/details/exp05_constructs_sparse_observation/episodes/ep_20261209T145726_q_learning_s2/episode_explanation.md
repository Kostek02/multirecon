# Episode explanation: ep_20261209T145726_q_learning_s2

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 9 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 7.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3, 4, 5, 8, 9]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: pivot(jump01) — Q margin=34.0237 runner_up=2.3735
- Step 3: service_scan(internal) — Q margin=6.71 runner_up=0.649
- Step 4: service_scan(dmz) — Q margin=4.2265 runner_up=0.0
- Step 5: host_discovery(dmz) — Q margin=5.9392 runner_up=0.0
- Step 6: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Reachability oracle complete — all subnets scanned, critical path traversed.

## Metrics

- Regret vs oracle: **5** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4444**
