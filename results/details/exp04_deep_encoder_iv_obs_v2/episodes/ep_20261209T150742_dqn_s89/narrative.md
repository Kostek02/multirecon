# Episode narrative: ep_20261209T150742_dqn_s89

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 89
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=3.1656 | — |
| 3 | host_discovery(corp) | 4 | 0.00 | Q margin=0.1317 | — |
| 4 | pivot(bridge01) | 1 | 0.00 | Q margin=4.6408 | — |
| 5 | service_scan(dmz) | 4 | 0.00 | Q margin=2.3679 | — |
| 6 | pivot(apex01) | 1 | 0.00 | Q margin=12.3384 | — |
| 7 | service_scan(sink) | 8 | 0.00 | Q margin=2.6561 | — |
| 8 | service_scan(corp) | 6 | 0.00 | Q margin=4.2425 | — |
| 9 | service_scan(ops) | 6 | 0.00 | Q margin=3.2019 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=10.1335 | — |
| 11 | host_discovery(sink) | 1 | 0.00 | Q margin=0.963 | — |
| 12 | host_discovery(dc) | 1 | 1.00 | Q margin=4.2592 | — |

## ASCII summary

```
Episode: ep_20261209T150742_dqn_s89  strategy=dqn  seed=89  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.15   0.15   0.00     42.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.15   0.15   0.00     33.0      21
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(corp)         +4h   0.35   0.15   0.00     39.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   4  pivot(bridge01)            +1net   0.35   0.15   0.00     33.0      18
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(dmz)         +2h,+2s   0.45   0.25   0.00     27.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   6  pivot(apex01)              +1net   0.45   0.25   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +4h,+4s   0.65   0.45   0.00     57.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(corp)        +1h,+5s   0.70   0.70   0.00     32.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   9  service_scan(ops)         +3h,+3s   0.85   0.85   0.00     42.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.85   0.85   0.00     33.0       2
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  host_discovery(sink)         +1h   0.90   0.85   0.00      9.0       1
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  12  host_discovery(dc)           +1h   0.95   0.85   1.00      9.0       0 *crit*
      valid_actions=6
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0

Finished: 12 steps, critical=1.00, service=0.85, reason=budget_exhausted
Critical discovered at step 12
```
