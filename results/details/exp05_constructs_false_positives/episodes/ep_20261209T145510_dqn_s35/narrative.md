# Episode narrative: ep_20261209T145510_dqn_s35

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 35
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=0.8535 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=0.9577 | — |
| 3 | service_scan(dmz) | 0 | 0.00 | Q margin=0.4099 | redundant |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=0.1516 | — |
| 5 | pivot(decoy01) | 1 | 0.00 | Q margin=9.0853 | — |
| 6 | host_discovery(internal) | 1 | 1.00 | Q margin=0.0777 | — |
| 7 | host_discovery(honeypot) | 1 | 1.00 | Q margin=1.1367 | — |
| 8 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0339 | redundant |

## ASCII summary

```
Episode: ep_20261209T145510_dqn_s35  strategy=dqn  seed=35  backend=stochastic_fixture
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
   3  service_scan(dmz)              —   0.40   0.40   0.00     -5.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  service_scan(dmz)         +1h,+1s   0.60   0.60   0.00     27.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(decoy01)             +1net   0.60   0.60   0.00     33.0       3
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(internal)     +1h   0.80   0.60   1.00      9.0       2 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   7  host_discovery(honeypot)     +1h   1.00   0.60   1.00      9.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  host_discovery(internal)       —   1.00   0.60   1.00     14.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 8 steps, critical=1.00, service=0.60, reason=budget_exhausted
Critical discovered at step 6
```
