# Episode narrative: ep_20261209T150540_dqn_s96

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 96
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=4.1738 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=0.4622 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=7.4704 | — |
| 4 | service_scan(corp) | 10 | 0.00 | Q margin=7.7173 | — |
| 5 | pivot(bridge01) | 1 | 0.00 | Q margin=7.6634 | — |
| 6 | service_scan(ops) | 0 | 0.00 | Q margin=3.9043 | redundant |
| 7 | service_scan(ops) | 4 | 0.00 | Q margin=3.9043 | — |
| 8 | pivot(relay01) | 1 | 0.00 | Q margin=7.8515 | — |
| 9 | service_scan(ops) | 0 | 0.00 | Q margin=2.0344 | redundant |
| 10 | service_scan(ops) | 2 | 0.00 | Q margin=2.0344 | — |

## ASCII summary

```
Episode: ep_20261209T150540_dqn_s96  strategy=dqn  seed=96  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.20   0.20   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  service_scan(corp)        +5h,+5s   0.45   0.45   0.00     72.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   5  pivot(bridge01)            +1net   0.45   0.45   0.00     33.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(ops)              —   0.45   0.45   0.00     -5.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(ops)         +2h,+2s   0.55   0.55   0.00     27.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   8  pivot(relay01)             +1net   0.55   0.55   0.00     33.0       6
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
   9  service_scan(ops)              —   0.55   0.55   0.00     -5.0       3
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  service_scan(ops)         +1h,+1s   0.60   0.60   0.00     12.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0

Finished: 10 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
