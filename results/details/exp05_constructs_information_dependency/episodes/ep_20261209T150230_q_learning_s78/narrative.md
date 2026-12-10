# Episode narrative: ep_20261209T150230_q_learning_s78

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 78
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 7 | 0.00 | Q margin=51.9443 | — |
| 2 | service_scan(corp) | 9 | 0.00 | Q margin=62.1553 | — |
| 3 | subnet_discovery(ops) | 4 | 0.00 | Q margin=21.9516 | — |
| 4 | host_discovery(dmz) | 1 | 0.00 | Q margin=4.6573 | — |
| 5 | service_scan(ops) | 4 | 0.00 | Q margin=2.0135 | — |
| 6 | pivot(bastion01) | 1 | 0.00 | Q margin=6.27 | — |
| 7 | host_discovery(ops) | 0 | 0.00 | Q margin=0.0 | redundant |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0705 | redundant |
| 9 | host_discovery(secure) | 4 | 1.00 | Q margin=7.41 | — |
| 10 | host_discovery(ops) | 0 | 1.00 | Q margin=0.0 | redundant |
| 11 | service_scan(dmz) | 1 | 1.00 | Q margin=0.38 | — |
| 12 | service_scan(dmz) | 0 | 1.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(ops) | 0 | 1.00 | Q margin=0.0 | redundant |
| 14 | host_discovery(secure) | 0 | 1.00 | Q margin=0.0 | redundant |
| 15 | service_scan(corp) | 0 | 1.00 | Q margin=0.0 | redundant |
| 16 | host_discovery(secure) | 0 | 1.00 | Q margin=0.0 | redundant |

## ASCII summary

```
Episode: ep_20261209T150230_q_learning_s78  strategy=q_learning  seed=78  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s,+1net   0.19   0.19   0.00     57.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=7
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  service_scan(corp)        +4h,+4s,+1net   0.44   0.44   0.00     72.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=9
      q_learning: Q=76.4992 margin=62.1553
      scan_duration_ms=0
   3  subnet_discovery(ops)        +4h   0.69   0.44   0.00     38.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=29.3616 margin=21.9516
      scan_duration_ms=0
   4  host_discovery(dmz)          +1h   0.75   0.44   0.00      9.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=4.6573 margin=4.6573
      scan_duration_ms=0
   5  service_scan(ops)            +4s   0.75   0.69   0.00     17.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=2.0135 margin=2.0135
      scan_duration_ms=0
   6  pivot(bastion01)           +1net   0.75   0.69   0.00     33.0      16
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.27 margin=6.27
   7  host_discovery(ops)            —   0.75   0.69   0.00     -3.0      15
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.75   0.69   0.00     -3.0      14
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0705 margin=0.0705
      scan_duration_ms=0
   9  host_discovery(secure)       +4h   1.00   0.69   1.00     39.0      13 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=4
      q_learning: Q=7.41 margin=7.41
      scan_duration_ms=0
  10  host_discovery(ops)            —   1.00   0.69   1.00     -3.0      12
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  11  service_scan(dmz)            +1s   1.00   0.75   1.00      2.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=0.38 margin=0.38
      scan_duration_ms=0
  12  service_scan(dmz)              —   1.00   0.75   1.00     -5.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(ops)            —   1.00   0.75   1.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(secure)         —   1.00   0.75   1.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  service_scan(corp)             —   1.00   0.75   1.00     -5.0       1
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(secure)         —   1.00   0.75   1.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 16 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 9
```
