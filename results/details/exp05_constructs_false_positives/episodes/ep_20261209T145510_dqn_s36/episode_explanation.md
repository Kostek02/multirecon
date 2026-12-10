# Episode explanation: ep_20261209T145510_dqn_s36

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=0.00, service=0.60, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [1, 2, 7, 8]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: service_scan(dmz) — 0.4211
- Step 3: service_scan(dmz) — 0.3484
- Step 4: pivot(decoy01) — 2.3737
- Step 5: pivot(jump01) — 4.9866
- Step 6: host_discovery(honeypot) — 0.0292
- Step 7: host_discovery(honeypot) — 0.3467
- Step 8: host_discovery(honeypot) — 0.2697

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
