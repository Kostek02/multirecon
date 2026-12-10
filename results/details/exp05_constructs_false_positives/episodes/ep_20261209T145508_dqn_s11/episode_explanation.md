# Episode explanation: ep_20261209T145508_dqn_s11

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 8.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(decoy01) — 0.9405
- Step 3: host_discovery(dmz) — 1.3786
- Step 4: pivot(jump01) — 2.2579
- Step 5: host_discovery(honeypot) — 0.2764
- Step 6: service_scan(honeypot) — 0.7159
- Step 7: service_scan(honeypot) — 1.2643
- Step 8: host_discovery(internal) — 0.5252

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: jump01 unlocks internal with critical db01; decoy01 unlocks honeypot dead-end.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
