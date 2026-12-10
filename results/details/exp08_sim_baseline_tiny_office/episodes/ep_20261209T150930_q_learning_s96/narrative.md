# Episode narrative: ep_20261209T150930_q_learning_s96

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=36.1793 | — |
| 2 | host_discovery(dmz) | 1 | 0.00 | Q margin=29.1321 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=34.3036 | — |
| 4 | service_scan(dmz) | 1 | 0.00 | Q margin=5.3791 | — |
| 5 | service_scan(internal) | 0 | 0.00 | Q margin=5.5134 | redundant |
| 6 | host_discovery(internal) | 0 | 0.00 | Q margin=5.6203 | redundant |
| 7 | host_discovery(internal) | 2 | 1.00 | Q margin=2.6685 | — |
| 8 | stop | 0 | 1.00 | Q margin=0.4983 | — |

## ASCII summary

```
Episode: ep_20261209T150930_q_learning_s96  strategy=q_learning  seed=96  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      47
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=74.5907 margin=36.1793
      scan_duration_ms=0
   2  host_discovery(dmz)          +1h   0.75   0.50   0.00      9.0      46
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=33.0127 margin=29.1321
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.75   0.50   0.00     33.0      44
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=34.3036 margin=34.3036
   4  service_scan(dmz)            +1s   0.75   0.75   0.00      2.0      41
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.1491 margin=5.3791
      scan_duration_ms=0
   5  service_scan(internal)         —   0.75   0.75   0.00     -5.0      38
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=9.6734 margin=5.5134
      scan_duration_ms=0
   6  host_discovery(internal)       —   0.75   0.75   0.00     -3.0      37
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=6.9203 margin=5.6203
      scan_duration_ms=0
   7  host_discovery(internal)  +1h,+1s   1.00   1.00   1.00     14.0      36 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=2.6685 margin=2.6685
      scan_duration_ms=0
   8  stop                           —   1.00   1.00   1.00      0.0      36
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.1983 margin=0.4983

Finished: 8 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 7
```
