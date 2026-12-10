# Episode narrative: ep_20261209T150739_dqn_s63

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 63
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
| 7 | service_scan(sink) | 12 | 0.00 | Q margin=3.8888 | — |
| 8 | service_scan(corp) | 4 | 0.00 | Q margin=2.0948 | — |
| 9 | service_scan(ops) | 4 | 0.00 | Q margin=3.4333 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=5.3665 | — |
| 11 | subnet_discovery(dc) | 1 | 1.00 | Q margin=0.0215 | — |

## ASCII summary

```
Episode: ep_20261209T150739_dqn_s63  strategy=dqn  seed=63  backend=stochastic_fixture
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
   7  service_scan(sink)        +6h,+6s   0.80   0.55   0.00     87.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=12
      scan_duration_ms=0
   8  service_scan(corp)           +4s   0.80   0.75   0.00     17.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  service_scan(ops)         +2h,+2s   0.90   0.85   0.00     27.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.90   0.85   0.00     33.0       2
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  subnet_discovery(dc)         +1h   0.95   0.85   1.00      8.0       0 *crit*
      valid_actions=11
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.85, reason=budget_exhausted
Critical discovered at step 11
```
