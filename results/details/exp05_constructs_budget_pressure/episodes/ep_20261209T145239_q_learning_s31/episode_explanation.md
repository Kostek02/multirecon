# Episode explanation: ep_20261209T145239_q_learning_s31

- **Strategy:** q_learning
- **Scenario:** budget_pressure_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=0.75, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1, 3, 7]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=37.8223 runner_up=36.6706
- Step 2: subnet_discovery(dmz) — Q margin=3.7356 runner_up=0.0
- Step 3: host_discovery(dmz) — Q margin=2.9498 runner_up=0.0
- Step 4: service_scan(dmz) — Q margin=11.7933 runner_up=0.0
- Step 5: pivot(jump01) — Q margin=16.5164 runner_up=0.0
- Step 6: host_discovery(internal) — Q margin=3.1522 runner_up=0.8
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Pivot via jump01 to unlock internal.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5714**
