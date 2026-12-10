# Episode explanation: ep_20261209T145244_q_learning_s83

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 7]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: pivot(jump01) — Q margin=3.3 runner_up=0.0
- Step 3: host_discovery(dmz) — Q margin=0.9 runner_up=0.0
- Step 4: service_scan(dmz) — Q margin=0.2 runner_up=0.0
- Step 5: host_discovery(internal) — Q margin=0.919 runner_up=0.0
- Step 6: subnet_discovery(internal) — Q margin=0.32 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Service scan internal to enumerate hosts and services on reachable subnet.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
