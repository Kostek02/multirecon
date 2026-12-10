# Episode narrative: ep_20261209T145739_dqn_s35

- **Strategy:** dqn
- **Scenario:** sparse_observation_v1
- **Seed:** 35
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=1.8859 | redundant |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=1.9585 | redundant |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=1.9814 | — |
| 4 | service_scan(dmz) | 2 | 0.00 | Q margin=2.6907 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=5.2458 | — |
| 6 | host_discovery(internal) | 0 | 0.00 | Q margin=1.6226 | redundant |
| 7 | host_discovery(internal) | 1 | 1.00 | Q margin=3.4857 | — |

## ASCII summary

```
Episode: ep_20261209T145739_dqn_s35  strategy=dqn  seed=35  backend=stochastic_fixture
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
   3  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0       7
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  service_scan(dmz)         +1h,+1s   0.50   0.50   0.00     12.0       4
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.50   0.50   0.00     33.0       2
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(internal)       —   0.50   0.50   0.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(internal)     +1h   0.75   0.50   1.00      9.0       0 *crit*
      valid_actions=3
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 7 steps, critical=1.00, service=0.50, reason=budget_exhausted
Critical discovered at step 7
```
