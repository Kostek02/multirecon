# Episode explanation: ep_20261209T145515_dqn_s82

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.80, reason=budget_exhausted).
Critical asset first reached at step 5.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [8]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(jump01) — 0.9577
- Step 3: service_scan(dmz) — 0.4099
- Step 4: pivot(decoy01) — 9.041
- Step 5: host_discovery(internal) — 0.0345
- Step 6: host_discovery(honeypot) — 1.2777
- Step 7: service_scan(internal) — 0.1216
- Step 8: host_discovery(internal) — 0.5604

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Locate critical db01 mysql on internal subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **True**
- Oracle alignment score: **0.5**
