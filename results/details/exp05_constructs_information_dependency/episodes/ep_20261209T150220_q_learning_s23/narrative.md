# Episode narrative: ep_20261209T150220_q_learning_s23

- **Strategy:** q_learning
- **Scenario:** information_dependency_v2
- **Seed:** 23
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=51.9443 | — |
| 2 | host_discovery(dmz) | 2 | 0.00 | Q margin=3.9771 | — |
| 3 | service_scan(dmz) | 3 | 0.00 | Q margin=3.8643 | — |
| 4 | host_discovery(corp) | 4 | 0.00 | Q margin=27.6145 | — |
| 5 | service_scan(corp) | 5 | 0.00 | Q margin=23.9276 | — |
| 6 | host_discovery(ops) | 4 | 0.00 | Q margin=22.1219 | — |
| 7 | service_scan(ops) | 4 | 0.00 | Q margin=2.28 | — |
| 8 | host_discovery(ops) | 0 | 0.00 | Q margin=0.0 | redundant |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 10 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.2957 | redundant |
| 11 | pivot(bastion01) | 1 | 0.00 | Q margin=6.27 | — |
| 12 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 13 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 14 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0 | redundant |
| 15 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant |
| 16 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant |
| 17 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(corp) | 0 | 0.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T150220_q_learning_s23  strategy=q_learning  seed=23  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.12   0.12   0.00     27.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=110.6047 margin=51.9443
      scan_duration_ms=0
   2  host_discovery(dmz)          +2h   0.25   0.12   0.00     19.0      26
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=3.9771 margin=3.9771
      scan_duration_ms=0
   3  service_scan(dmz)         +2s,+1net   0.25   0.25   0.00     22.0      23
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=3
      q_learning: Q=3.8643 margin=3.8643
      scan_duration_ms=0
   4  host_discovery(corp)         +4h   0.50   0.25   0.00     39.0      22
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=27.6145 margin=27.6145
      scan_duration_ms=0
   5  service_scan(corp)        +4s,+1net   0.50   0.50   0.00     32.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=5
      q_learning: Q=23.9713 margin=23.9276
      scan_duration_ms=0
   6  host_discovery(ops)          +4h   0.75   0.50   0.00     39.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=22.1219 margin=22.1219
      scan_duration_ms=0
   7  service_scan(ops)            +4s   0.75   0.75   0.00     17.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=2.28 margin=2.28
      scan_duration_ms=0
   8  host_discovery(ops)            —   0.75   0.75   0.00     -3.0      14
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      13
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0      12
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.2957 margin=0.2957
      scan_duration_ms=0
  11  pivot(bastion01)           +1net   0.75   0.75   0.00     33.0      10
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.27 margin=6.27
  12  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       9
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.75   0.75   0.00     -3.0       7
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  15  host_discovery(corp)           —   0.75   0.75   0.00     -3.0       6
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  16  host_discovery(corp)           —   0.75   0.75   0.00     -3.0       5
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  17  host_discovery(corp)           —   0.75   0.75   0.00     -3.0       4
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  18  host_discovery(corp)           —   0.75   0.75   0.00     -3.0       3
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  19  host_discovery(corp)           —   0.75   0.75   0.00     -3.0       2
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  20  host_discovery(corp)           —   0.75   0.75   0.00     -3.0       1
      valid_actions=9
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  21  host_discovery(corp)           —   0.75   0.75   0.00     -3.0       0
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 21 steps, critical=0.00, service=0.75, reason=budget_exhausted
```
