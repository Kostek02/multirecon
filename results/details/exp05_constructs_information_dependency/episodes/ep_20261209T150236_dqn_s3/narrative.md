# Episode narrative: ep_20261209T150236_dqn_s3

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 3
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 0 | 0.00 | Q margin=3.785 | redundant |
| 3 | service_scan(corp) | 7 | 0.00 | Q margin=3.8382 | — |
| 4 | service_scan(ops) | 6 | 0.00 | Q margin=7.9548 | — |
| 5 | pivot(bastion01) | 1 | 0.00 | Q margin=4.6976 | — |
| 6 | service_scan(secure) | 8 | 1.00 | Q margin=1.6621 | — |
| 7 | service_scan(dmz) | 0 | 1.00 | Q margin=1.1306 | redundant |
| 8 | service_scan(ops) | 0 | 1.00 | Q margin=0.2514 | redundant |
| 9 | service_scan(ops) | 2 | 1.00 | Q margin=2.1007 | — |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=1.1957 | redundant |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.5502 | redundant |
| 12 | host_discovery(corp) | 0 | 1.00 | Q margin=0.1052 | redundant |
| 13 | host_discovery(corp) | 1 | 1.00 | Q margin=0.7675 | — |

## ASCII summary

```
Episode: ep_20261209T150236_dqn_s3  strategy=dqn  seed=3  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s,+1net   0.25   0.25   0.00     72.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   2  service_scan(corp)             —   0.25   0.25   0.00     -5.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   3  service_scan(corp)        +3h,+3s,+1net   0.44   0.44   0.00     57.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=7
      scan_duration_ms=0
   4  service_scan(ops)         +3h,+3s   0.62   0.62   0.00     42.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(bastion01)           +1net   0.62   0.62   0.00     33.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   6  service_scan(secure)      +4h,+4s   0.88   0.88   1.00     57.0      13 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=8
      scan_duration_ms=0
   7  service_scan(dmz)              —   0.88   0.88   1.00     -5.0      10
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(ops)              —   0.88   0.88   1.00     -5.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  service_scan(ops)         +1h,+1s   0.94   0.94   1.00     12.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.94   0.94   1.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(corp)           —   0.94   0.94   1.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(corp)         +1h   1.00   0.94   1.00      9.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0

Finished: 13 steps, critical=1.00, service=0.94, reason=budget_exhausted
Critical discovered at step 6
```
