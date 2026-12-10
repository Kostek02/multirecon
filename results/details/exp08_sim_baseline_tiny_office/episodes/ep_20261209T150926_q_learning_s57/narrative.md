# Episode narrative: ep_20261209T150926_q_learning_s57

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Seed:** 57
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=36.1793 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=36.258 | — |
| 3 | subnet_discovery(internal) | 0 | 0.00 | Q margin=7.3262 | redundant |
| 4 | host_discovery(internal) | 2 | 1.00 | Q margin=7.9672 | — |
| 5 | stop | 0 | 1.00 | Q margin=0.1275 | — |

## ASCII summary

```
Episode: ep_20261209T150926_q_learning_s57  strategy=q_learning  seed=57  backend=stochastic_fixture
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.75   0.75   0.00     42.0      47
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=74.5907 margin=36.1793
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.75   0.75   0.00     33.0      45
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=44.201 margin=36.258
   3  subnet_discovery(internal)       —   0.75   0.75   0.00     -4.0      43
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=12.1408 margin=7.3262
      scan_duration_ms=0
   4  host_discovery(internal)  +1h,+1s   1.00   1.00   1.00     14.0      42 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      q_learning: Q=12.4936 margin=7.9672
      scan_duration_ms=0
   5  stop                           —   1.00   1.00   1.00      0.0      42
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1
      q_learning: Q=0.0 margin=0.1275

Finished: 5 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 4
```
