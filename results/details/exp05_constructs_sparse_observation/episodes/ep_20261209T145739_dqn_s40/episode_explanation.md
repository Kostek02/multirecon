# Episode explanation: ep_20261209T145739_dqn_s40

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.50, reason=budget_exhausted).
Critical asset first reached at step 3.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

## Decision highlights

- Step 1: service_scan(dmz) — 1.8859
- Step 2: pivot(jump01) — 2.3416
- Step 3: host_discovery(internal) — 1.4615
- Step 4: host_discovery(internal) — 0.9929
- Step 5: host_discovery(internal) — 1.4898
- Step 6: host_discovery(internal) — 1.4659
- Step 7: host_discovery(internal) — 1.459
- Step 8: host_discovery(internal) — 1.4541
- Step 9: host_discovery(internal) — 1.4504
- Step 10: host_discovery(internal) — 1.4509
- Step 11: host_discovery(internal) — 1.4123
- Step 12: host_discovery(internal) — 1.3724
- Step 13: host_discovery(internal) — 1.3143

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **9** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3077**
