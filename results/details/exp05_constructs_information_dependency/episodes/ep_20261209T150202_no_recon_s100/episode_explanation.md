# Episode explanation: ep_20261209T150202_no_recon_s100

- **Strategy:** no_recon
- **Scenario:** information_dependency_v2
- **Backend:** stochastic_fixture

## Summary

Episode ended after 1 steps (critical=0.00, service=0.00, reason=stop).
Critical asset was **not** discovered.

## Stopping

Policy always selects stop on first decision. (service=0.00 at stop)

## Decision highlights

- Step 1: stop — —

## Oracle divergence

First divergence from validator oracle at step 1.
Oracle expected: Enumerate DMZ; web01 reveals env_file → unlock_corp_subnet.

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **False**
- Oracle alignment score: **1.0**
