# Episode narrative: ep_20261209T150532_dqn_s31

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 31
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 0 | 0.00 | Q margin=4.1738 | redundant |
| 2 | service_scan(dmz) | 10 | 0.00 | Q margin=4.1738 | — |
| 3 | pivot(apex01) | 1 | 0.00 | Q margin=2.493 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=9.5229 | — |
| 5 | service_scan(corp) | 10 | 0.00 | Q margin=8.7117 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=7.2142 | — |
| 7 | service_scan(ops) | 4 | 0.00 | Q margin=2.7575 | — |
| 8 | pivot(relay01) | 1 | 0.00 | Q margin=13.1303 | — |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=0.4369 | redundant |
| 10 | service_scan(ops) | 0 | 0.00 | Q margin=0.4369 | redundant |

## ASCII summary

```
Episode: ep_20261209T150532_dqn_s31  strategy=dqn  seed=31  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)              —   0.00   0.00   0.00     -5.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   2  service_scan(dmz)         +5h,+5s   0.25   0.25   0.00     72.0      20
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   3  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      18
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   4  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      16
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(corp)        +5h,+5s   0.50   0.50   0.00     72.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.50   0.50   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(ops)         +2h,+2s   0.60   0.60   0.00     27.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   8  pivot(relay01)             +1net   0.60   0.60   0.00     33.0       6
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(ops)              —   0.60   0.60   0.00     -5.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  service_scan(ops)              —   0.60   0.60   0.00     -5.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
