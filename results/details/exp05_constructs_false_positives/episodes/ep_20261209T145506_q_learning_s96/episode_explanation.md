# Episode explanation: ep_20261209T145506_q_learning_s96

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
- Step 2: service_scan(dmz) — Q margin=30.0616 runner_up=0.9
- Step 3: pivot(decoy01) — Q margin=44.2742 runner_up=2.9304
- Step 4: pivot(jump01) — Q margin=35.673 runner_up=1.4855
- Step 5: host_discovery(honeypot) — Q margin=10.218 runner_up=1.2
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
