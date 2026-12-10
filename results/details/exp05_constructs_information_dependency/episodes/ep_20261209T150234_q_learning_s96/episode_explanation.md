# Episode explanation: ep_20261209T150234_q_learning_s96

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 24 steps (critical=0.00, service=0.44, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=51.9443 runner_up=58.6604
- Step 2: service_scan(dmz) — Q margin=69.5198 runner_up=5.2002
- Step 3: service_scan(corp) — Q margin=40.2869 runner_up=14.6183
- Step 4: host_discovery(ops) — Q margin=12.3423 runner_up=0.9
- Step 5: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 6: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 8: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 10: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 11: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 15: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 17: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 18: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 19: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 20: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 21: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 22: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 23: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 24: host_discovery(corp) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **18** steps
- Exploitation success: **False**
- Oracle alignment score: **0.25**
