# Episode explanation: ep_20261209T150231_q_learning_s84

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 19 steps (critical=0.00, service=0.69, reason=budget_exhausted).
Critical asset was **not** discovered.

## Stopping

Budget exhausted (no voluntary stop). See regret_vs_oracle_steps in metrics.json for over-reconnaissance.

Information plateau steps (zero new facts on scan): [6, 7, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19]

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=51.9443 runner_up=58.6604
- Step 2: subnet_discovery(dmz) — Q margin=19.5785 runner_up=0.9
- Step 3: service_scan(dmz) — Q margin=35.2497 runner_up=0.0
- Step 4: service_scan(corp) — Q margin=37.8018 runner_up=13.752
- Step 5: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 6: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 7: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 8: service_scan(corp) — Q margin=0.0 runner_up=0.0
- Step 9: host_discovery(dmz) — Q margin=1.4936 runner_up=0.099
- Step 10: service_scan(ops) — Q margin=18.0079 runner_up=0.0
- Step 11: host_discovery(dmz) — Q margin=0.0 runner_up=0.0
- Step 12: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 13: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 14: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 15: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 16: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 17: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 18: host_discovery(corp) — Q margin=0.0 runner_up=0.0
- Step 19: host_discovery(corp) — Q margin=0.0 runner_up=0.0

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **13** steps
- Exploitation success: **False**
- Oracle alignment score: **0.3158**
