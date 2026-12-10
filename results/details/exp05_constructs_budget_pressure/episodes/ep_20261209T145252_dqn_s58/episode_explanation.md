# Episode explanation: ep_20261209T145252_dqn_s58

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 5 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 5.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3]

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: pivot(jump01) — 5.1237
- Step 3: service_scan(dmz) — 3.3177
- Step 4: service_scan(dmz) — 3.2405
- Step 5: subnet_discovery(internal) — 0.3818

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **1** steps
- Exploitation success: **False**
- Oracle alignment score: **0.8**
