# Episode narrative: ep_20261209T145744_human_s1

- **Strategy:** human
- **Scenario:** sparse_observation_v1
- **Seed:** 1
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | — | — |
| 2 | pivot(jump01) | 0 | 0.00 | — | — |
| 3 | service_scan(internal) | 0 | 0.00 | — | — |
| 4 | stop | 0 | 0.00 | — | — |

## ASCII summary

```
Episode: ep_20261209T145744_human_s1  strategy=human  seed=1  backend=stochastic_fixture
Scenario: sparse_observation_v1  sha256=cc3cd48d26b9…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.25   0.25   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  pivot(jump01)                  —   0.25   0.25   0.00      0.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
   3  service_scan(internal)         —   0.25   0.25   0.00      0.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
   4  stop                           —   0.25   0.25   0.00      0.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=0.00 steps_after_critical=None

Finished: 2 steps, critical=0.00, service=0.25, reason=stop
```
