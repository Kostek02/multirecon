# Sim-to-real report — exp08_sim_to_real_small_office

## Transfer matrix

| Component | Transfers | Notes |
| --------- | --------- | ----- |
| Scan-parse-knowledge boundary | Partial | Fixture vs live XML may differ |
| Heuristic rules | Partial | Depends on banner/service fidelity |
| Tabular Q-learning | Limited | State aliasing + fixture-trained Q |
| DQN | Limited | Requires obs_v2 + live calibration |
| Pivot abstraction | No | Not executed in live Docker range |

## Parity report

# Fixture vs live parity — small_office

## dmz
- offline hash: 0a4a9136855d8397
- live hash: cdefb56c2c62eaf0
- match: False

## user_lan
- offline hash: 0a4a9136855d8397
- live hash: 965351018a65bd93
- match: False

## server_lan
- offline hash: 0a4a9136855d8397
- live hash: 2db4178c37bd6548
- match: False


## Transfer RCA

# Transfer RCA — exp08_sim_to_real_small_office

## Summary comparison

| Strategy | Backend | Critical | Steps | Service cov | Redundancy | Success |
| -------- | ------- | -------- | ----- | ----------- | ---------- | ------- |
| dqn | offline_fixture | 1.0 | 6.0 | 1.0 | 0.0 | 1.0 |
| heuristic | offline_fixture | 1.0 | 9.0 | 1.0 | 0.0 | 1.0 |
| q_learning | offline_fixture | 1.0 | 7.0 | 1.0 | 0.0 | 1.0 |
| dqn | live | 1.0 | 6.0 | 1.0 | 0.0 | 1.0 |
| heuristic | live | 1.0 | 9.0 | 1.0 | 0.0 | 1.0 |
| q_learning | live | 1.0 | 7.0 | 1.0 | 0.0 | 1.0 |

## Classification

- **Heuristic:** partial transfer — critical asset found live but path degraded (9.0 steps vs 7.0 offline Q-L baseline).
- **Contributing factors:** `phantom_host_filtering`, sparse live scan ranges, heuristic R1 catalogue stopping under incomplete service coverage.

## Episode diagnostics

## Q-table state space

- States in checkpoint: 3138
- Mean actions per state: 1.5

## Q-Learning live episode

- Unseen state steps: 1
- Unique state keys: 7
- Phantom hosts filtered: 0
- Redundant actions: 0
- First oracle divergence: None

## Scoped sim-to-real claim (protocol v1.0.1)

- Heuristic may claim **critical discovery** maintenance live (with efficiency caveat).
- Q-L may **not** claim transfer; report as negative evidence for fixture-trained tabular policies.
- Do not retrain checkpoint to reverse outcome without protocol amendment.


## What does not transfer (and why)

- Learned policies trained on offline fixtures encounter banner/version drift live
- Stochastic observation parameters are not calibrated to live miss rates
- Enterprise-scale scenarios lack validated_live status

## Recommended follow-up

- Expand validated_live beyond tiny_office/small_office
- Run DQN transfer arm with obs_v2 + parity-gated deployment
