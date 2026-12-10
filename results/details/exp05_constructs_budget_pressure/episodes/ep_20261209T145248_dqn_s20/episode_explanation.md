# Episode explanation: ep_20261209T145248_dqn_s20

- **Strategy:** dqn
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5]

## Decision highlights

- Step 1: service_scan(dmz) — 6.0491
- Step 2: pivot(jump01) — 4.831
- Step 3: service_scan(dmz) — 3.5882
- Step 4: subnet_discovery(internal) — 0.3151
- Step 5: subnet_discovery(internal) — 0.4078
- Step 6: host_discovery(internal) — 5.0402

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
