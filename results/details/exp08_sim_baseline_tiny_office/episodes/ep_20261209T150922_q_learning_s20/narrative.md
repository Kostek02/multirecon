# Episode narrative: ep_20261209T150922_q_learning_s20

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Seed:** 20
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=36.1793 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=39.1262 | — |
| 3 | subnet_discovery(internal) | 0 | 0.00 | Q margin=10.8541 | redundant |
| 4 | host_discovery(internal) | 2 | 1.00 | Q margin=2.0846 | — |
| 5 | service_scan(dmz) | 0 | 1.00 | Q margin=1.2 | redundant |
| 6 | service_scan(internal) | 0 | 1.00 | Q margin=0.0 | redundant |
| 7 | service_scan(dmz) | 2 | 1.00 | Q margin=0.0 | — |
| 8 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0 | redundant |
| 9 | host_discovery(internal) | 0 | 1.00 | Q margin=0.0 | redundant |
| 10 | host_discovery(internal) | 0 | 1.00 | Q margin=1.4 | redundant |
| 11 | service_scan(internal) | 0 | 1.00 | Q margin=0.0 | redundant |
| 12 | stop | 0 | 1.00 | Q margin=0.0 | — |

## ASCII summary

```
Episode: ep_20261209T150922_q_learning_s20  strategy=q_learning  seed=20  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0      47
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=74.5907 margin=36.1793
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.50   0.50   0.00     33.0      45
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=39.1262 margin=39.1262
   3  subnet_discovery(internal)       —   0.50   0.50   0.00     -4.0      43
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=13.1341 margin=10.8541
      scan_duration_ms=0
   4  host_discovery(internal)  +1h,+1s   0.75   0.75   1.00     14.0      42 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=3.2846 margin=2.0846
      scan_duration_ms=0
   5  service_scan(dmz)              —   0.75   0.75   1.00     -5.0      39
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.2 margin=1.2
      scan_duration_ms=0
   6  service_scan(internal)         —   0.75   0.75   1.00     -5.0      36
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   7  service_scan(dmz)         +1h,+1s   1.00   1.00   1.00     12.0      33
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(internal)       —   1.00   1.00   1.00     14.0      32
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(internal)       —   1.00   1.00   1.00     -3.0      31
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(internal)       —   1.00   1.00   1.00     -3.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.4 margin=1.4
      scan_duration_ms=0
  11  service_scan(internal)         —   1.00   1.00   1.00     -5.0      27
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  12  stop                           —   1.00   1.00   1.00      0.0      27
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=8
      q_learning: Q=0.0 margin=0.0

Finished: 12 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 4
```
