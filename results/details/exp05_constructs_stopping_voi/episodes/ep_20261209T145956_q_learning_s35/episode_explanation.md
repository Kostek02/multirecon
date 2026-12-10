# Episode explanation: ep_20261209T145956_q_learning_s35

- **Strategy:** q_learning
- **Scenario:** stopping_voi
- **Backend:** stochastic_fixture

## Summary

Episode ended after 7 steps (critical=1.00, service=1.00, reason=budget_exhausted).
Critical asset first reached at step 3.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [4, 7]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=40.8647 runner_up=35.8781
- Step 2: pivot(jump01) — Q margin=34.6994 runner_up=1.7504
- Step 3: service_scan(internal) — Q margin=11.3688 runner_up=1.0426
- Step 4: subnet_discovery(internal) — Q margin=9.0266 runner_up=1.3732
- Step 5: service_scan(dmz) — Q margin=7.8592 runner_up=0.0
- Step 6: subnet_discovery(internal) — Q margin=9.1317 runner_up=0.2346
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 4.
Oracle expected: Critical asset discovered; continued enumeration has diminishing VoI.

## Metrics

- Regret vs oracle: **3** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5714**
