# Episode narrative: ep_20261209T145503_q_learning_s69

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Seed:** 69
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=69.9508 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=64.8908 | — |
| 3 | pivot(decoy01) | 1 | 0.00 | Q margin=43.0084 | — |
| 4 | subnet_discovery(internal) | 0 | 0.00 | Q margin=15.4434 | redundant |
| 5 | host_discovery(honeypot) | 1 | 0.00 | Q margin=7.9358 | — |
| 6 | subnet_discovery(internal) | 1 | 1.00 | Q margin=5.7596 | — |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145503_q_learning_s69  strategy=q_learning  seed=69  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.60   0.60   0.00     57.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=107.8812 margin=69.9508
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.60   0.60   0.00     33.0      11
      valid_actions=6
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=76.2683 margin=64.8908
   3  pivot(decoy01)             +1net   0.60   0.60   0.00     33.0       9
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=47.4754 margin=43.0084
   4  subnet_discovery(internal)       —   0.60   0.60   0.00     -4.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=16.6434 margin=15.4434
      scan_duration_ms=0
   5  host_discovery(honeypot)     +1h   0.80   0.60   0.00      9.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=7.9358 margin=7.9358
      scan_duration_ms=0
   6  subnet_discovery(internal)     +1h   1.00   0.60   1.00      8.0       4 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=6.9596 margin=5.7596
      scan_duration_ms=0
   7  host_discovery(dmz)            —   1.00   0.60   1.00     14.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.60   1.00     14.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 10 steps, critical=1.00, service=0.60, reason=budget_exhausted
Critical discovered at step 6
```
