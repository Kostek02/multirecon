# Episode narrative: ep_20261209T150241_dqn_s36

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 36
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 2 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(dmz) | 0 | 0.00 | Q margin=6.2362 | redundant |
| 3 | service_scan(dmz) | 7 | 0.00 | Q margin=5.8531 | — |
| 4 | service_scan(corp) | 7 | 0.00 | Q margin=4.1962 | — |
| 5 | service_scan(ops) | 8 | 0.00 | Q margin=3.2216 | — |
| 6 | pivot(bastion01) | 1 | 0.00 | Q margin=3.7448 | — |
| 7 | service_scan(secure) | 6 | 1.00 | Q margin=1.0509 | — |
| 8 | host_discovery(corp) | 0 | 1.00 | Q margin=1.4058 | redundant |
| 9 | host_discovery(corp) | 0 | 1.00 | Q margin=0.7169 | redundant |
| 10 | service_scan(secure) | 2 | 1.00 | Q margin=0.0474 | — |
| 11 | host_discovery(corp) | 1 | 1.00 | Q margin=0.9854 | — |
| 12 | stop | 0 | 1.00 | Q margin=3.7065 | — |

## ASCII summary

```
Episode: ep_20261209T150241_dqn_s36  strategy=dqn  seed=36  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +1h,+1s   0.06   0.06   0.00     12.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   2  service_scan(dmz)              —   0.06   0.06   0.00     -5.0      24
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(dmz)         +3h,+3s,+1net   0.25   0.25   0.00     57.0      21
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   4  service_scan(corp)        +3h,+3s,+1net   0.44   0.44   0.00     57.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   5  service_scan(ops)         +4h,+4s   0.69   0.69   0.00     57.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   6  pivot(bastion01)           +1net   0.69   0.69   0.00     33.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   7  service_scan(secure)      +3h,+3s   0.88   0.88   1.00     42.0      10 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=6
      scan_duration_ms=0
   8  host_discovery(corp)           —   0.88   0.88   1.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(corp)           —   0.88   0.88   1.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  service_scan(secure)      +1h,+1s   0.94   0.94   1.00     12.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  11  host_discovery(corp)         +1h   1.00   0.94   1.00      9.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
  12  stop                           —   1.00   0.94   1.00      0.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=5

Finished: 12 steps, critical=1.00, service=0.94, reason=stop
Critical discovered at step 7
```
