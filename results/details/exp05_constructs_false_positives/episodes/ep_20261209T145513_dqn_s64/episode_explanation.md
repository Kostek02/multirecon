# Episode explanation: ep_20261209T145513_dqn_s64

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 8 steps (critical=0.00, service=0.60, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [5, 7, 8]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(jump01) — 0.9577
- Step 3: service_scan(dmz) — 0.4099
- Step 4: pivot(decoy01) — 8.9665
- Step 5: host_discovery(honeypot) — 0.0106
- Step 6: host_discovery(honeypot) — 0.0841
- Step 7: service_scan(honeypot) — 0.5098
- Step 8: host_discovery(honeypot) — 0.2697

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Locate critical db01 mysql on internal subnet.

## Metrics

- Regret vs oracle: **4** steps
- Exploitation success: **False**
- Oracle alignment score: **0.5**
