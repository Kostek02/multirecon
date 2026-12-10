# Episode narrative: ep_20261209T150008_dqn_s46

- **Strategy:** dqn
- **Scenario:** stopping_voi
- **Seed:** 46
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=2.8777 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=1.3744 | — |
| 3 | service_scan(internal) | 2 | 1.00 | Q margin=0.5706 | — |
| 4 | subnet_discovery(internal) | 2 | 1.00 | Q margin=0.1658 | — |
| 5 | service_scan(dmz) | 0 | 1.00 | Q margin=3.1981 | redundant |
| 6 | service_scan(dmz) | 0 | 1.00 | Q margin=3.1653 | redundant |

## ASCII summary

```
Episode: ep_20261209T150008_dqn_s46  strategy=dqn  seed=46  backend=stochastic_fixture
Scenario: stopping_voi  sha256=fa9828cc3a27…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(internal)    +1h,+1s   0.60   0.60   1.00     12.0       8 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
   4  subnet_discovery(internal)  +1h,+1s   0.80   0.80   1.00     13.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   5  service_scan(dmz)              —   0.80   0.80   1.00     -5.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   6  service_scan(dmz)              —   0.80   0.80   1.00     -5.0       0
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 6 steps, critical=1.00, service=0.80, reason=budget_exhausted
Critical discovered at step 3
```
