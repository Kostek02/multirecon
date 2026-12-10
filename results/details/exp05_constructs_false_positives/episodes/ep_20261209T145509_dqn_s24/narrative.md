# Episode narrative: ep_20261209T145509_dqn_s24

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 24
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=0.8535 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=0.9577 | — |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=0.4099 | — |
| 4 | pivot(decoy01) | 1 | 0.00 | Q margin=8.9665 | — |
| 5 | host_discovery(honeypot) | 0 | 0.00 | Q margin=0.0106 | redundant |
| 6 | host_discovery(honeypot) | 1 | 0.00 | Q margin=0.0841 | — |
| 7 | service_scan(honeypot) | 1 | 0.00 | Q margin=0.5098 | — |
| 8 | host_discovery(internal) | 1 | 1.00 | Q margin=1.6959 | — |

## ASCII summary

```
Episode: ep_20261209T145509_dqn_s24  strategy=dqn  seed=24  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(dmz)         +1h,+1s   0.60   0.60   0.00     12.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  pivot(decoy01)             +1net   0.60   0.60   0.00     33.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(honeypot)       —   0.60   0.60   0.00     -3.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(honeypot)     +1h   0.80   0.60   0.00      9.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  service_scan(honeypot)       +1s   0.80   0.80   0.00      2.0       1
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  host_discovery(internal)     +1h   1.00   0.80   1.00      9.0       0 *crit*
      valid_actions=4
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 8 steps, critical=1.00, service=0.80, reason=budget_exhausted
Critical discovered at step 8
```
