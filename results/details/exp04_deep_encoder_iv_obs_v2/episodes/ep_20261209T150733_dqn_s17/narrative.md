# Episode narrative: ep_20261209T150733_dqn_s17

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 17
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=7.5178 | — |
| 3 | host_discovery(corp) | 5 | 0.00 | Q margin=0.1234 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=3.8539 | — |
| 5 | service_scan(dmz) | 2 | 0.00 | Q margin=3.1733 | — |
| 6 | pivot(apex01) | 1 | 0.00 | Q margin=12.3394 | — |
| 7 | service_scan(sink) | 8 | 0.00 | Q margin=3.8888 | — |
| 8 | service_scan(ops) | 4 | 0.00 | Q margin=3.163 | — |
| 9 | service_scan(ops) | 2 | 0.00 | Q margin=4.1553 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=12.8133 | — |
| 11 | host_discovery(sink) | 0 | 0.00 | Q margin=1.9416 | redundant |
| 12 | host_discovery(sink) | 2 | 0.00 | Q margin=1.9308 | — |

## ASCII summary

```
Episode: ep_20261209T150733_dqn_s17  strategy=dqn  seed=17  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(corp)         +5h   0.45   0.20   0.00     49.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.45   0.20   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(dmz)         +1h,+1s   0.50   0.25   0.00     12.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(apex01)              +1net   0.50   0.25   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +4h,+4s   0.70   0.45   0.00     57.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(ops)         +2h,+2s   0.80   0.55   0.00     27.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  service_scan(ops)         +1h,+1s   0.85   0.60   0.00     12.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.85   0.60   0.00     33.0       2
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(sink)           —   0.85   0.60   0.00     -3.0       1
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(sink)         +2h   0.95   0.60   0.00     19.0       0
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0

Finished: 12 steps, critical=0.00, service=0.60, reason=budget_exhausted
```
