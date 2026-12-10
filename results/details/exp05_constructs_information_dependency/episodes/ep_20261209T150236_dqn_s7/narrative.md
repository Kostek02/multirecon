# Episode narrative: ep_20261209T150236_dqn_s7

- **Strategy:** dqn
- **Scenario:** information_dependency_v2
- **Seed:** 7
- **Backend:** stochastic_fixture

## Step trace

| Step | Action | Facts | Critical | Rule / policy | Notes |
| ---- | ------ | ----- | -------- | ------------- | ----- |
| 1 | service_scan(dmz) | 9 | 0.00 | Q margin=6.2346 | — |
| 2 | service_scan(corp) | 9 | 0.00 | Q margin=3.785 | — |
| 3 | service_scan(ops) | 8 | 0.00 | Q margin=5.1981 | — |
| 4 | pivot(bastion01) | 1 | 0.00 | Q margin=1.7822 | — |
| 5 | service_scan(secure) | 4 | 1.00 | Q margin=0.3122 | — |
| 6 | subnet_discovery(dmz) | 0 | 1.00 | Q margin=0.5536 | redundant |
| 7 | service_scan(ops) | 0 | 1.00 | Q margin=0.3186 | redundant |
| 8 | service_scan(secure) | 4 | 1.00 | Q margin=1.299 | — |
| 9 | stop | 0 | 1.00 | Q margin=2.3674 | — |

## ASCII summary

```
Episode: ep_20261209T150236_dqn_s7  strategy=dqn  seed=7  backend=stochastic_fixture
Scenario: information_dependency_v2  sha256=37b05e2729d8…

Step  Action                     ΔKnow  Hosts    Svc   Crit   Reward  Budget
----------------------------------------------------------------------------------
   1  service_scan(dmz)         +4h,+4s,+1net   0.25   0.25   0.00     72.0      27
      valid_actions=4
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   2  service_scan(corp)        +4h,+4s,+1net   0.50   0.50   0.00     72.0      24
      valid_actions=7
      step_outcome: Δcrit=0.00 facts=9
      scan_duration_ms=0
   3  service_scan(ops)         +4h,+4s   0.75   0.75   0.00     57.0      21
      valid_actions=10
      step_outcome: Δcrit=0.00 facts=8
      scan_duration_ms=0
   4  pivot(bastion01)           +1net   0.75   0.75   0.00     33.0      19
      valid_actions=11
      step_outcome: Δcrit=0.00 facts=1
   5  service_scan(secure)      +2h,+2s   0.88   0.88   1.00     27.0      16 *crit*
      valid_actions=13
      step_outcome: Δcrit=1.00 facts=4
      scan_duration_ms=0
   6  subnet_discovery(dmz)          —   0.88   0.88   1.00     -4.0      14
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   7  service_scan(ops)              —   0.88   0.88   1.00     -5.0      11
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      scan_duration_ms=0
   8  service_scan(secure)      +2h,+2s   1.00   1.00   1.00     27.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=4
      scan_duration_ms=0
   9  stop                           —   1.00   1.00   1.00      0.0       8
      valid_actions=13
      step_outcome: Δcrit=0.00 facts=0
      stopping: crit=1.00 steps_after_critical=4

Finished: 9 steps, critical=1.00, service=1.00, reason=stop
Critical discovered at step 5
```
