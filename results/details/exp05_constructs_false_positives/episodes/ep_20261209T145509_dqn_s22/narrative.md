# Episode narrative: ep_20261209T145509_dqn_s22

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 22
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=0.8535 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=1.1619 | — |
| 3 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0722 | redundant |
| 4 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.1371 | redundant |
| 5 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.1522 | — |
| 6 | pivot(decoy01) | 1 | 0.00 | Q margin=8.2666 | — |
| 7 | host_discovery(internal) | 1 | 1.00 | Q margin=1.4666 | — |
| 8 | service_scan(honeypot) | 0 | 1.00 | Q margin=0.1528 | redundant |
| 9 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3103 | redundant |
| 10 | host_discovery(internal) | 0 | 1.00 | Q margin=0.2528 | redundant |

## ASCII summary

```
Episode: ep_20261209T145509_dqn_s22  strategy=dqn  seed=22  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     57.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(dmz)            —   0.40   0.40   0.00     -3.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  host_discovery(dmz)            —   0.40   0.40   0.00     -3.0       9
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   5  host_discovery(dmz)          +1h   0.60   0.40   0.00      9.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  pivot(decoy01)             +1net   0.60   0.40   0.00     33.0       6
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   7  host_discovery(internal)     +1h   0.80   0.40   1.00      9.0       5 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   8  service_scan(honeypot)         —   0.80   0.40   1.00     -5.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(internal)       —   0.80   0.40   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(internal)       —   0.80   0.40   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 10 steps, critical=1.00, service=0.40, reason=budget_exhausted
Critical discovered at step 7
```
