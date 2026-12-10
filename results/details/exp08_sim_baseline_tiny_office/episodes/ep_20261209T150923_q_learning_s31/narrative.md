# Episode narrative: ep_20261209T150923_q_learning_s31

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Seed:** 31
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=36.1793 | redundant |
| 2 | host_discovery(dmz) | 2 | 0.00 | Q margin=5.7292 | — |
| 3 | service_scan(dmz) | 4 | 0.00 | Q margin=6.2405 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=23.3722 | — |
| 5 | service_scan(internal) | 2 | 1.00 | Q margin=5.5134 | — |
| 6 | stop | 0 | 1.00 | Q margin=0.0102 | — |

## ASCII summary

```
Episode: ep_20261209T150923_q_learning_s31  strategy=q_learning  seed=31  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      47
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=74.5907 margin=36.1793
      scan_duration_ms=0
   2  host_discovery(dmz)          +2h   0.50   0.00   0.00     19.0      46
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=7.5292 margin=5.7292
      scan_duration_ms=0
   3  service_scan(dmz)         +1h,+3s   0.75   0.75   0.00     22.0      43
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=9.5405 margin=6.2405
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.75   0.75   0.00     33.0      41
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=24.8816 margin=23.3722
   5  service_scan(internal)    +1h,+1s   1.00   1.00   1.00     12.0      38 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=9.6734 margin=5.5134
      scan_duration_ms=0
   6  stop                           —   1.00   1.00   1.00      0.0      38
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0102 margin=0.0102

Finished: 6 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 5
```
