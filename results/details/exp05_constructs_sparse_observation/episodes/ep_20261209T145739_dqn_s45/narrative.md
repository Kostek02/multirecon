# Episode narrative: ep_20261209T145739_dqn_s45

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Seed:** 45
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=1.8859 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=7.5858 | — |
| 3 | host_discovery(internal) | 0 | 0.00 | Q margin=0.6114 | redundant |
| 4 | host_discovery(internal) | 1 | 1.00 | Q margin=0.8032 | — |
| 5 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3852 | redundant |
| 6 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3772 | redundant |
| 7 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3691 | redundant |
| 8 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3583 | redundant |
| 9 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3456 | redundant |
| 10 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3479 | redundant |
| 11 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3491 | redundant |
| 12 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3503 | redundant |
| 13 | host_discovery(internal) | 0 | 1.00 | Q margin=0.3516 | redundant |

## ASCII summary

```
Episode: ep_20261209T145739_dqn_s45  strategy=dqn  seed=45  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.75   0.75   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.75   0.75   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(internal)       —   0.75   0.75   0.00     -3.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   4  host_discovery(internal)     +1h   1.00   0.75   1.00      9.0       9 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   5  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(internal)       —   1.00   0.75   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 13 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 4
```
