# Episode narrative: ep_20261209T145737_dqn_s20

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Seed:** 20
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=1.8859 | redundant |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=1.9585 | redundant |
| 3 | service_scan(dmz) | 4 | 0.00 | Q margin=1.9814 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=3.9454 | — |
| 5 | host_discovery(internal) | 1 | 1.00 | Q margin=2.3924 | — |
| 6 | host_discovery(internal) | 0 | 1.00 | Q margin=1.0696 | redundant |
| 7 | host_discovery(internal) | 0 | 1.00 | Q margin=1.0008 | redundant |
| 8 | host_discovery(internal) | 0 | 1.00 | Q margin=0.9321 | redundant |
| 9 | host_discovery(internal) | 0 | 1.00 | Q margin=1.234 | redundant |

## ASCII summary

```
Episode: ep_20261209T145737_dqn_s20  strategy=dqn  seed=20  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      10
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(dmz)         +2h,+2s   0.50   0.50   0.00     27.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       5
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(internal)     +1h   0.75   0.50   1.00      9.0       4 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   6  host_discovery(internal)       —   0.75   0.50   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(internal)       —   0.75   0.50   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  host_discovery(internal)       —   0.75   0.50   1.00     14.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(internal)       —   0.75   0.50   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 9 steps, critical=1.00, service=0.50, reason=budget_exhausted
Critical discovered at step 5
```
