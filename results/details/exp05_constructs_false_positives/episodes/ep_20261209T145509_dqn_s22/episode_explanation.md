# Episode explanation: ep_20261209T145509_dqn_s22

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Backend:** stochastic_fixture

## Summary

Episode ended after 10 steps (critical=1.00, service=0.40, reason=budget_exhausted).
Critical asset first reached at step 7.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [3, 4, 8, 9, 10]

## Decision highlights

- Step 1: service_scan(dmz) — 0.8535
- Step 2: pivot(jump01) — 1.1619
- Step 3: host_discovery(dmz) — 0.0722
- Step 4: host_discovery(dmz) — 0.1371
- Step 5: host_discovery(dmz) — 0.1522
- Step 6: pivot(decoy01) — 8.2666
- Step 7: host_discovery(internal) — 1.4666
- Step 8: service_scan(honeypot) — 0.1528
- Step 9: host_discovery(internal) — 0.3103
- Step 10: host_discovery(internal) — 0.2528

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Locate critical db01 mysql on internal subnet.

## Metrics

- Regret vs oracle: **6** steps
- Exploitation success: **False**
- Oracle alignment score: **0.4**
