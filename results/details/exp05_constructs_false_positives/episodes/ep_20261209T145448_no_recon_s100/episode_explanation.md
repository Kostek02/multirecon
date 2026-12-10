# Episode explanation: ep_20261209T145448_no_recon_s100

- **Strategy:** no_recon
- **Scenario:** false_positives_v1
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
Oracle expected: Full DMZ service scan disambiguates SSH on jump01 vs decoy01 trap pivot.

## Metrics

- Regret vs oracle: **0** steps
- Exploitation success: **False**
- Oracle alignment score: **1.0**
