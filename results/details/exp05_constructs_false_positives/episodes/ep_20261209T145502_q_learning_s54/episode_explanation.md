# Episode explanation: ep_20261209T145502_q_learning_s54

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 12 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 10.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 6, 7, 8, 9, 11, 12]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=69.9508 runner_up=37.9305
- Step 2: pivot(decoy01) — Q margin=32.2751 runner_up=3.3
- Step 3: host_discovery(honeypot) — Q margin=14.6549 runner_up=0.8
- Step 4: pivot(jump01) — Q margin=20.9404 runner_up=0.0
- Step 5: host_discovery(internal) — Q margin=1.3403 runner_up=0.564
- Step 6: host_discovery(honeypot) — Q margin=4.0374 runner_up=0.0
- Step 7: host_discovery(honeypot) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(dmz) — Q margin=1.4 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(internal) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **8** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3333**
