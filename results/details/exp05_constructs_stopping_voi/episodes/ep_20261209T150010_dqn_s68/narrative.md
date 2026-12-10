# Episode narrative: ep_20261209T150010_dqn_s68

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Seed:** 68
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=2.8777 | — |
| 2 | service_scan(dmz) | 2 | 0.00 | Q margin=3.6407 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=3.5715 | — |
| 4 | service_scan(internal) | 2 | 1.00 | Q margin=0.9263 | — |
| 5 | subnet_discovery(internal) | 2 | 1.00 | Q margin=0.4413 | — |
| 6 | service_scan(dmz) | 2 | 1.00 | Q margin=2.9421 | — |

## ASCII summary

```
Episode: ep_20261209T150010_dqn_s68  strategy=dqn  seed=68  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.20   0.20   0.00     12.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  service_scan(dmz)         +1h,+1s   0.40   0.40   0.00     12.0      10
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   3  pivot(jump01)              +1net   0.40   0.40   0.00     33.0       8
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(internal)    +1h,+1s   0.60   0.60   1.00     12.0       5 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   5  subnet_discovery(internal)  +1h,+1s   0.80   0.80   1.00     28.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  service_scan(dmz)         +1h,+1s   1.00   1.00   1.00     12.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0

Finished: 6 steps, critical=1.00, service=1.00, reason=budget_exhausted
Critical discovered at step 4
```
