# Episode narrative: ep_20261209T150738_dqn_s58

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 58
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=15.2556 | — |
| 3 | service_scan(sink) | 6 | 0.00 | Q margin=0.9641 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=0.252 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=21.2833 | — |
| 6 | subnet_discovery(corp) | 4 | 0.00 | Q margin=0.1114 | — |
| 7 | pivot(bridge01) | 1 | 0.00 | Q margin=7.4212 | — |
| 8 | service_scan(corp) | 6 | 0.00 | Q margin=0.0767 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=0.6024 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=7.5703 | — |
| 11 | service_scan(sink) | 6 | 0.00 | Q margin=4.5538 | — |

## ASCII summary

```
Episode: ep_20261209T150738_dqn_s58  strategy=dqn  seed=58  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s   0.20   0.20   0.00     57.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.20   0.20   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  service_scan(sink)        +3h,+3s   0.35   0.35   0.00     42.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.40   0.35   0.00      9.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.40   0.35   0.00     33.0      15
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  subnet_discovery(corp)       +4h   0.60   0.35   0.00     38.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   7  pivot(bridge01)            +1net   0.60   0.35   0.00     33.0      11
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   8  service_scan(corp)        +1h,+5s   0.65   0.60   0.00     32.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  service_scan(ops)         +3h,+3s   0.80   0.75   0.00     42.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.80   0.75   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(sink)        +3h,+3s   0.95   0.90   0.00     42.0       0
      valid_actions=16
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.90, reason=budget_exhausted
```
