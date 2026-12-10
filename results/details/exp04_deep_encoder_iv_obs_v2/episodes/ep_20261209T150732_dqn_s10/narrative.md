# Episode narrative: ep_20261209T150732_dqn_s10

- **Strategy:** dqn
- **Scenario:** deep_chain_v1
- **Seed:** 10
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 10 | 0.00 | Q margin=3.8322 | — |
| 2 | pivot(apex01) | 1 | 0.00 | Q margin=1.8141 | — |
| 3 | pivot(jump01) | 1 | 0.00 | Q margin=18.0655 | — |
| 4 | subnet_discovery(corp) | 3 | 0.00 | Q margin=0.568 | — |
| 5 | host_discovery(corp) | 2 | 0.00 | Q margin=0.3788 | — |
| 6 | pivot(bridge01) | 1 | 0.00 | Q margin=4.4748 | — |
| 7 | service_scan(sink) | 8 | 0.00 | Q margin=3.8332 | — |
| 8 | service_scan(ops) | 4 | 0.00 | Q margin=4.1232 | — |
| 9 | service_scan(corp) | 5 | 0.00 | Q margin=1.4686 | — |
| 10 | pivot(relay01) | 1 | 0.00 | Q margin=4.2874 | — |
| 11 | service_scan(dc) | 2 | 1.00 | Q margin=1.4901 | — |

## ASCII summary

```
Episode: ep_20261209T150732_dqn_s10  strategy=dqn  seed=10  backend=stochastic_fixture
Scenario: deep_chain_v1  sha256=3d3a0b096da8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +5h,+5s   0.25   0.25   0.00     72.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=10
      scan_duration_ms=0
   2  pivot(apex01)              +1net   0.25   0.25   0.00     33.0      21
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
   3  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      19
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   4  subnet_discovery(corp)       +3h   0.40   0.25   0.00     28.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=3
      scan_duration_ms=0
   5  host_discovery(corp)         +2h   0.50   0.25   0.00     19.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   6  pivot(bridge01)            +1net   0.50   0.25   0.00     33.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(sink)        +4h,+4s   0.70   0.45   0.00     57.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   8  service_scan(ops)         +2h,+2s   0.80   0.55   0.00     27.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  service_scan(corp)           +5s   0.80   0.80   0.00     22.0       5
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=5
      scan_duration_ms=0
  10  pivot(relay01)             +1net   0.80   0.80   0.00     33.0       3
      valid_actions=14
      step_outcome: Δcrit=0.00 facts=1
  11  service_scan(dc)          +1h,+1s   0.85   0.85   1.00     12.0       0 *crit*
      valid_actions=16
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0

Finished: 11 steps, critical=1.00, service=0.85, reason=budget_exhausted
Critical discovered at step 11
```
