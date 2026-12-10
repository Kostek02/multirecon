# Episode narrative: ep_20261209T145513_dqn_s67

- **Strategy:** dqn
- **Scenario:** false_positives_v1
- **Seed:** 67
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 4 | 0.00 | Q margin=0.8535 | — |
| 2 | pivot(decoy01) | 1 | 0.00 | Q margin=1.2494 | — |
| 3 | host_discovery(dmz) | 1 | 0.00 | Q margin=1.5061 | — |
| 4 | pivot(jump01) | 1 | 0.00 | Q margin=3.0073 | — |
| 5 | host_discovery(honeypot) | 1 | 0.00 | Q margin=0.3494 | — |
| 6 | service_scan(honeypot) | 1 | 0.00 | Q margin=0.7239 | — |
| 7 | host_discovery(internal) | 1 | 1.00 | Q margin=0.4852 | — |
| 8 | stop | 0 | 1.00 | Q margin=0.2626 | — |

## ASCII summary

```
Episode: ep_20261209T145513_dqn_s67  strategy=dqn  seed=67  backend=stochastic_fixture
Scenario: false_positives_v1  sha256=ccf8ec823e76…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +2h,+2s   0.40   0.40   0.00     27.0      13
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   2  pivot(decoy01)             +1net   0.40   0.40   0.00     33.0      11
      valid_actions=5
      step_outcome: Δcrit=0.00 facts=1
   3  host_discovery(dmz)          +1h   0.60   0.40   0.00      9.0      10
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   4  pivot(jump01)              +1net   0.60   0.40   0.00     33.0       8
      valid_actions=8
      step_outcome: Δcrit=0.00 facts=1
   5  host_discovery(honeypot)     +1h   0.80   0.40   0.00     24.0       7
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   6  service_scan(honeypot)       +1s   0.80   0.60   0.00     17.0       4
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=1
      scan_duration_ms=0
   7  host_discovery(internal)     +1h   1.00   0.60   1.00      9.0       3 *crit*
      valid_actions=10
      step_outcome: Δcrit=1.00 facts=1
      scan_duration_ms=0
   8  stop                           —   1.00   0.60   1.00      0.0       3
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=1

Finished: 8 steps, critical=1.00, service=0.60, reason=stop
Critical discovered at step 7
```
