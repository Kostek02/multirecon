# Episode explanation: ep_20261209T150236_dqn_s3

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 13 steps (critical=1.00, service=0.94, reason=budget_exhausted).
Critical asset first reached at step 6.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [2, 7, 8, 10, 11, 12]

## Decision highlights

- Step 1: service_scan(dmz) — 6.2346
- Step 2: service_scan(corp) — 3.785
- Step 3: service_scan(corp) — 3.8382
- Step 4: service_scan(ops) — 7.9548
- Step 5: pivot(bastion01) — 4.6976
- Step 6: service_scan(secure) — 1.6621
- Step 7: service_scan(dmz) — 1.1306
- Step 8: service_scan(ops) — 0.2514
- Step 9: service_scan(ops) — 2.1007
- Step 10: host_discovery(dmz) — 1.1957
- Step 11: host_discovery(dmz) — 0.5502
- Step 12: host_discovery(corp) — 0.1052
- Step 13: host_discovery(corp) — 0.7675

## Oracle divergence

First divergence from validator oracle at step 3.
Oracle expected: Enumerate ops; bastion01 reveals ops_token required to pivot into secure.

## Metrics

- Regret vs oracle: **7** steps
- Exploitation success: **True**
- Oracle alignment score: **0.4615**
