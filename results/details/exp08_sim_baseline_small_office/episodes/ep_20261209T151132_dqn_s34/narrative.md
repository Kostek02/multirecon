# Episode narrative: ep_20261209T151132_dqn_s34

- **Strategy:** dqn
- **Scenario:** small_office
- **Seed:** 34
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=1.8962 | — |
| 2 | pivot(jump01) | 1 | 0.00 | Q margin=0.7858 | — |
| 3 | host_discovery(dmz) | 2 | 0.00 | Q margin=1.1902 | — |
| 4 | service_scan(user_lan) | 6 | 0.00 | Q margin=2.604 | — |
| 5 | pivot(files01) | 1 | 0.00 | Q margin=4.9459 | — |
| 6 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.7108 | redundant |
| 7 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.6798 | redundant |
| 8 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.6489 | redundant |
| 9 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.618 | redundant |
| 10 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.587 | redundant |
| 11 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.5477 | redundant |
| 12 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.5018 | redundant |
| 13 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.4559 | redundant |
| 14 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.41 | redundant |
| 15 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.3641 | redundant |
| 16 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.3182 | redundant |
| 17 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.2723 | redundant |
| 18 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.2281 | redundant |
| 19 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.1874 | redundant |
| 20 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.1467 | redundant |
| 21 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.1027 | redundant |
| 22 | host_discovery(dmz) | 0 | 0.00 | Q margin=0.0509 | redundant |
| 23 | service_scan(dmz) | 2 | 0.00 | Q margin=0.0138 | — |
| 24 | service_scan(server_lan) | 2 | 1.00 | Q margin=1.4042 | — |
| 25 | stop | 0 | 1.00 | Q margin=3.1236 | — |

## ASCII summary

```
Episode: ep_20261209T151132_dqn_s34  strategy=dqn  seed=34  backend=stochastic_fixture
Scenario: small_office  sha256=b5e94535f3be…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.25   0.25   0.00     27.0      37
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(jump01)              +1net   0.25   0.25   0.00     33.0      35
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(dmz)          +2h   0.50   0.25   0.00     19.0      34
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
   4  service_scan(user_lan)    +3h,+3s   0.88   0.62   0.00     42.0      31
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=6
      scan_duration_ms=0
   5  pivot(files01)             +1net   0.88   0.62   0.00     33.0      29
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   6  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      28
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      27
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      26
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   9  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      25
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  10  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      24
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  11  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      23
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  12  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      22
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  13  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  14  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      20
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  15  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      19
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  16  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      18
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  17  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      17
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  18  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      16
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  19  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      15
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  20  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      14
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  21  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      13
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  22  host_discovery(dmz)            —   0.88   0.62   0.00     -3.0      12
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
  23  service_scan(dmz)            +2s   0.88   0.88   0.00      7.0       9
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=2
      scan_duration_ms=0
  24  service_scan(server_lan)  +1h,+1s   1.00   1.00   1.00     12.0       6 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=2
      scan_duration_ms=0
  25  stop                           —   1.00   1.00   1.00      0.0       6
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 25 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 24
```
