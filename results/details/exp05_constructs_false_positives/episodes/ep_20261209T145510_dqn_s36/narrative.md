# Episode narrative: ep_20261209T145510_dqn_s36

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 36
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=0.8535 | redundant |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=0.4211 | redundant |
| 3 | service_scan(dmz) | 6 | 0.00 | Q margin=0.3484 | — |
| 4 | pivot(decoy01) | 1 | 0.00 | Q margin=2.3737 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=4.9866 | — |
| 6 | host_discovery(honeypot) | 1 | 0.00 | Q margin=0.0292 | — |
| 7 | host_discovery(honeypot) | 0 | 0.00 | Q margin=0.3467 | redundant |
| 8 | host_discovery(honeypot) | 0 | 0.00 | Q margin=0.2697 | redundant |

## ASCII summary

```
Episode: ep_20261209T145510_dqn_s36  strategy=dqn  seed=36  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(dmz)         +3h,+3s   0.60   0.60   0.00     42.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  pivot(decoy01)             +1net   0.60   0.60   0.00     33.0       5
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   5  pivot(jump01)              +1net   0.60   0.60   0.00     33.0       3
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(honeypot)     +1h   0.80   0.60   0.00      9.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  host_discovery(honeypot)       —   0.80   0.60   0.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  host_discovery(honeypot)       —   0.80   0.60   0.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 8 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
