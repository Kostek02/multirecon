# Episode narrative: ep_20261209T145516_dqn_s96

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=0.8535 | — |
| 2 | pivot(decoy01) | 1 | 0.00 | Q margin=1.3773 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=4.1076 | — |
| 4 | host_discovery(internal) | 1 | 1.00 | Q margin=0.4025 | — |
| 5 | host_discovery(internal) | 0 | 1.00 | Q margin=0.2666 | redundant |
| 6 | host_discovery(internal) | 0 | 1.00 | Q margin=0.104 | redundant |
| 7 | host_discovery(honeypot) | 1 | 1.00 | Q margin=0.0127 | — |
| 8 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0212 | redundant |
| 9 | host_discovery(internal) | 0 | 1.00 | Q margin=0.2457 | redundant |
| 10 | host_discovery(internal) | 0 | 1.00 | Q margin=0.4945 | redundant |
| 11 | host_discovery(internal) | 0 | 1.00 | Q margin=0.7835 | redundant |
| 12 | host_discovery(internal) | 0 | 1.00 | Q margin=0.7419 | redundant |

## ASCII summary

```
Episode: ep_20261209T145516_dqn_s96  strategy=dqn  seed=96  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(decoy01)             +1net   0.40   0.40   0.00     33.0      11
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.40   0.40   0.00     33.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  host_discovery(internal)     +1h   0.60   0.40   1.00      9.0       8 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   5  host_discovery(internal)       —   0.60   0.40   1.00     -3.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(internal)       —   0.60   0.40   1.00     14.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(honeypot)     +1h   0.80   0.40   1.00      9.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   8  host_discovery(internal)       —   0.80   0.40   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(internal)       —   0.80   0.40   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(internal)       —   0.80   0.40   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(internal)       —   0.80   0.40   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(internal)       —   0.80   0.40   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.40, reason=budget_exhausted
Critical discovered at step 4
```
