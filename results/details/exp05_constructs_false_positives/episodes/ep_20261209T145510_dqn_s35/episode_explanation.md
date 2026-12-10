# Episode explanation: ep_20261209T145510_dqn_s35

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=1.00, service=0.60, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3, 8]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(jump01) — 0.9577
- Step 3: service_scan(dmz) — 0.4099
- Step 4: service_scan(dmz) — 0.1516
- Step 5: pivot(decoy01) — 9.0853
- Step 6: host_discovery(internal) — 0.0777
- Step 7: host_discovery(honeypot) — 1.1367
- Step 8: host_discovery(internal) — 0.0339

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Locate critical db01 mysql on internal subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
