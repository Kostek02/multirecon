# Episode narrative: ep_20261209T145517_human_s1

- **Strategy:** human
- **Scenario:** false_positives_v1
- **Seed:** 1
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | — | — |
| 2 | pivot(jump01) | 1 | 0.00 | — | — |
| 3 | service_scan(internal) | 2 | 1.00 | — | — |
| 4 | stop | 0 | 1.00 | — | — |

## ASCII summary

```
Episode: ep_20261209T145517_human_s1  strategy=human  seed=1  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.60   0.60   0.00     57.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.60   0.60   0.00     33.0      11
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(internal)    +1h,+1s   0.80   0.80   1.00     27.0       8 *crit*
      valid_actions=8
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   4  stop                           —   0.80   0.80   1.00      0.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 4 steps, critical=1.00, service=0.80, reason=stop
Critical discovered at step 3
```
