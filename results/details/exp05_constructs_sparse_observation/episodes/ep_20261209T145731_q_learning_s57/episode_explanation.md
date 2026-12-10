# Episode explanation: ep_20261209T145731_q_learning_s57

- **Strategy:** q_learning
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=0.00, service=0.75, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.75 at stop)

Information plateau steps (zero new facts on scan): [3, 5, 6]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=25.8246 runner_up=22.7035
- Step 2: pivot(jump01) — Q margin=34.0237 runner_up=2.3735
- Step 3: service_scan(internal) — Q margin=6.71 runner_up=0.649
- Step 4: service_scan(dmz) — Q margin=4.2265 runner_up=0.0
- Step 5: host_discovery(internal) — Q margin=4.1733 runner_up=0.0
- Step 6: service_scan(internal) — Q margin=0.0 runner_up=0.0
- Step 7: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Reachability oracle complete — all subnets scanned, critical path traversed.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
