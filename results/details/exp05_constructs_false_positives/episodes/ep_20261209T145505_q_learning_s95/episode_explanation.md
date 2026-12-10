# Episode explanation: ep_20261209T145505_q_learning_s95

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 7.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6, 8, 9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.9508 runner_up=37.9305
- Step 2: pivot(decoy01) — Q margin=38.9128 runner_up=2.7512
- Step 3: service_scan(dmz) — Q margin=24.6098 runner_up=0.51
- Step 4: host_discovery(honeypot) — Q margin=3.4922 runner_up=0.0
- Step 5: pivot(jump01) — Q margin=6.27 runner_up=0.0
- Step 6: host_discovery(honeypot) — Q margin=1.7864 runner_up=0.0
- Step 7: host_discovery(internal) — Q margin=8.2624 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
