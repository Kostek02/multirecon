# Episode narrative: ep_20261209T150741_dqn_s88

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 88
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 8 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=7.5178 | — |
| 3 | host_discovery(corp) | 4 | 0.00 | Q margin=0.1234 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=4.4061 | — |
| 5 | service_scan(dmz) | 2 | 0.00 | Q margin=3.1733 | — |
| 6 | pivot(apex01) | 1 | 0.00 | Q margin=12.3756 | — |
| 7 | service_scan(sink) | 4 | 0.00 | Q margin=2.9124 | — |
| 8 | service_scan(corp) | 6 | 0.00 | Q margin=0.4785 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=2.2491 | — |
| 10 | service_scan(sink) | 8 | 0.00 | Q margin=1.6673 | — |
| 11 | host_discovery(sink) | 0 | 0.00 | Q margin=1.3697 | redundant |

## ASCII summary

```
Episode: ep_20261209T150741_dqn_s88  strategy=dqn  seed=88  backend=stochastic_fixture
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
   3  host_discovery(corp)         +4h   0.40   0.20   0.00     39.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.40   0.20   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(dmz)         +1h,+1s   0.45   0.25   0.00     12.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(apex01)              +1net   0.45   0.25   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +2h,+2s   0.55   0.35   0.00     27.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   8  service_scan(corp)        +1h,+5s   0.60   0.60   0.00     32.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  service_scan(ops)         +3h,+3s   0.75   0.75   0.00     42.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  service_scan(sink)        +4h,+4s   0.95   0.95   0.00     57.0       1
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
  11  host_discovery(sink)           —   0.95   0.95   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0

Finished: 11 steps, critical=0.00, service=0.95, reason=budget_exhausted
```
