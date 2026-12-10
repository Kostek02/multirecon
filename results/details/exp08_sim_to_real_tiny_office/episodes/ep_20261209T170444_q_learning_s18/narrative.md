# Episode narrative: ep_20261209T170444_q_learning_s18

- **Strategy:** q_learning
- **Scenario:** tiny_office
- **Seed:** 18
- **Backend:** live

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 6 | 0.00 | Q margin=36.1793 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=36.258 | — |
| 3 | subnet_discovery(internal) | 1 | 1.00 | Q margin=7.3262 | — |
| 4 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 5 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 6 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 7 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 8 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 9 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 10 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 11 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 12 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 13 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 14 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 15 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 16 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 17 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 18 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 19 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 20 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 21 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 22 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 23 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 24 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 25 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 26 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 27 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 28 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 29 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 30 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 31 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 32 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 33 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 34 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 35 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 36 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 37 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 38 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 39 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 40 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 41 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 42 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 43 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 44 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 45 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |
| 46 | host_discovery(dmz) | 0 | 1.00 | Q margin=0.0 | redundant, unseen_state |

## ASCII summary

```
Episode: ep_20261209T170444_q_learning_s18  strategy=q_learning  seed=18  backend=live
Scenario: tiny_office  sha256=b5b3e653a035…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +3h,+3s   0.75   0.75   0.00     42.0      47
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=6
      q_learning: Q=74.5907 margin=36.1793
      scan_duration_ms=11894
   2  pivot(jump01)              +1net   0.75   0.75   0.00     33.0      45
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
      q_learning: Q=44.201 margin=36.258
   3  subnet_discovery(internal)     +1h   1.00   0.75   1.00     38.0      43 *crit*
      valid_actions=7
      step_outcome: Δcrit=1.00 facts=1
      q_learning: Q=12.1408 margin=7.3262
      scan_duration_ms=10875
   4  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      42
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5502
   5  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      41
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5500
   6  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      40
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5523
   7  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      39
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5517
   8  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      38
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5501
   9  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      37
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5546
  10  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      36
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5508
  11  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      35
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5532
  12  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      34
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5513
  13  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      33
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5522
  14  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      32
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5525
  15  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      31
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5521
  16  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      30
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5505
  17  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      29
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5511
  18  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      28
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5493
  19  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      27
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5505
  20  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      26
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5521
  21  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      25
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5563
  22  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5679
  23  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      23
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5522
  24  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      22
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5521
  25  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      21
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5523
  26  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      20
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5531
  27  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      19
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5531
  28  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      18
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5523
  29  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      17
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5525
  30  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      16
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5667
  31  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      15
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5511
  32  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      14
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5531
  33  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      13
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5486
  34  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      12
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5539
  35  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      11
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5552
  36  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5556
  37  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       9
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5533
  38  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       8
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5525
  39  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       7
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5546
  40  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       6
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5579
  41  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       5
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5584
  42  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       4
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5515
  43  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       3
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5546
  44  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       2
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5569
  45  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       1
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5542
  46  host_discovery(dmz)            —   1.00   0.75   1.00     -3.0       0
      valid_actions=3
      step_outcome: Δcrit=0.00 facts=0
      q_learning: Q=0.0 margin=0.0
      scan_duration_ms=5550

Finished: 46 steps, critical=1.00, service=0.75, reason=budget_exhausted
Critical discovered at step 3
```
