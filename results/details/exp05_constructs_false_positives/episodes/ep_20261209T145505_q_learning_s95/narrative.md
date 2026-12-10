# Episode narrative: ep_20261209T145505_q_learning_s95

- **Strategy:** q_learning
- **Scenario:** false_positives_v1
- **Seed:** 95
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=69.9508 | — |
| 2 | pivot(decoy01) | 1 | 0.00 | Q margin=38.9128 | — |
| 3 | service_scan(dmz) | 2 | 0.00 | Q margin=24.6098 | — |
| 4 | host_discovery(honeypot) | 1 | 0.00 | Q margin=3.4922 | — |
| 5 | pivot(jump01) | 1 | 0.00 | Q margin=6.27 | — |
| 6 | host_discovery(honeypot) | 0 | 0.00 | Q margin=1.7864 | redundant |
| 7 | host_discovery(internal) | 1 | 1.00 | Q margin=8.2624 | — |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T145505_q_learning_s95  strategy=q_learning  seed=95  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     42.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      q_learning: Q=107.8812 margin=69.9508
      scan_duration_ms=0
   2  pivot(decoy01)             +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=41.664 margin=38.9128
   3  service_scan(dmz)         +1h,+1s   0.60   0.60   0.00     27.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      q_learning: Q=25.1198 margin=24.6098
      scan_duration_ms=0
   4  host_discovery(honeypot)     +1h   0.80   0.60   0.00      9.0       7
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=3.4922 margin=3.4922
      scan_duration_ms=0
   5  pivot(jump01)              +1net   0.80   0.60   0.00     33.0       5
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=6.27 margin=6.27
   6  host_discovery(honeypot)       —   0.80   0.60   0.00     -3.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=1.7864 margin=1.7864
      scan_duration_ms=0
   7  host_discovery(internal)     +1h   1.00   0.60   1.00      9.0       3 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=8.2624 margin=8.2624
      scan_duration_ms=0
   8  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       2
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   1.00   0.60   1.00     14.0       1
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   1.00   0.60   1.00     -3.0       0
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=0

Finished: 10 steps, critical=1.00, service=0.60, reason=budget_exhausted
Critical discovered at step 7
```
