# Episode explanation: ep_20261209T150228_q_learning_s68

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 3 steps (critical=0.00, service=0.12, reason=stop).
Critical asset was **not** discovered.

## Stopping

stop (service=0.12 at stop)

## Decision highlights

- Step 1: service_scan(dmz) — Q margin=51.9443 runner_up=58.6604
- Step 2: host_discovery(dmz) — Q margin=8.4384 runner_up=1.8
- Step 3: stop — Q margin=0.3 runner_up=-0.3

## Oracle divergence

First divergence from validator oracle at step 2.
Oracle expected: Enumerate corp; app01 reveals database_hostname → unlock_ops_subnet.

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **False**
- Oracle alignment score: **1.0**
