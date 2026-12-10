# Episode explanation: ep_20261209T145458_q_learning_s15

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 7, 8, 9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.9508 runner_up=37.9305
- Step 2: pivot(jump01) — Q margin=64.8908 runner_up=11.3776
- Step 3: pivot(decoy01) — Q margin=43.0084 runner_up=4.467
- Step 4: subnet_discovery(internal) — Q margin=15.4434 runner_up=1.2
- Step 5: host_discovery(honeypot) — Q margin=7.9358 runner_up=0.0
- Step 6: subnet_discovery(internal) — Q margin=5.7596 runner_up=1.2
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Locate critical db01 mysql on internal subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
