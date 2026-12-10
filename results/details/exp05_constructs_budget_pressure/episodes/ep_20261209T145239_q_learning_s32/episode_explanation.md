# Episode explanation: ep_20261209T145239_q_learning_s32

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 6 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 5]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: pivot(jump01) — Q margin=36.8795 runner_up=3.4481
- Step 3: service_scan(dmz) — Q margin=12.8892 runner_up=1.2
- Step 4: host_discovery(internal) — Q margin=6.2906 runner_up=3.252
- Step 5: service_scan(internal) — Q margin=6.9768 runner_up=0.8
- Step 6: host_discovery(internal) — Q margin=4.7148 runner_up=0.887

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **2** steps
- Exploitation success: **False**
- Oracle alignment score: **0.6667**
