# Episode narrative: ep_20261209T145455_heuristic_s83

- **Strategy:** heuristic
- **Scenario:** false_positives_v1
- **Seed:** 83
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | host_discovery(dmz) | 2 | 0.00 | R4 | cat=0.0 |
| 2 | pivot(decoy01) | 1 | 0.00 | R2 | cat=0.3333 |
| 3 | pivot(jump01) | 1 | 0.00 | R2 | cat=0.3333 |
| 4 | service_scan(dmz) | 4 | 0.00 | R3 | cat=0.3333 |
| 5 | host_discovery(honeypot) | 1 | 0.00 | R4 | cat=0.6667 |
| 6 | host_discovery(internal) | 1 | 1.00 | R4 | cat=0.6667 |
| 7 | host_discovery(honeypot) | 0 | 1.00 | R6 | redundant, cat=0.6667 |
| 8 | host_discovery(honeypot) | 0 | 1.00 | R6 | redundant, cat=0.6667 |
| 9 | host_discovery(honeypot) | 0 | 1.00 | R6 | redundant, cat=0.6667 |
| 10 | host_discovery(honeypot) | 0 | 1.00 | R6 | redundant, cat=0.6667 |
| 11 | host_discovery(honeypot) | 0 | 1.00 | R6 | redundant, cat=0.6667 |
| 12 | host_discovery(honeypot) | 0 | 1.00 | R6 | redundant, cat=0.6667 |

## ASCII summary

```
Episode: ep_20261209T145455_heuristic_s83  strategy=heuristic  seed=83  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  host_discovery(dmz)          +2h   0.40   0.00   0.00     34.0      15
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      heuristic_rule=R4
      scan_duration_ms=0
   2  pivot(decoy01)             +1net   0.40   0.00   0.00     33.0      13
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   3  pivot(jump01)              +1net   0.40   0.00   0.00     33.0      11
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R2
   4  service_scan(dmz)         +1h,+3s   0.60   0.60   0.00     37.0       8
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      heuristic_rule=R3
      scan_duration_ms=0
   5  host_discovery(honeypot)     +1h   0.80   0.60   0.00      9.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   6  host_discovery(internal)     +1h   1.00   0.60   1.00      9.0       6 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      heuristic_rule=R4
      scan_duration_ms=0
   7  host_discovery(honeypot)       —   1.00   0.60   1.00     14.0       5
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   8  host_discovery(honeypot)       —   1.00   0.60   1.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
   9  host_discovery(honeypot)       —   1.00   0.60   1.00     -3.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  10  host_discovery(honeypot)       —   1.00   0.60   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  11  host_discovery(honeypot)       —   1.00   0.60   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0
  12  host_discovery(honeypot)       —   1.00   0.60   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      heuristic_rule=R6
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.60, reason=budget_exhausted
Critical discovered at step 6
```
