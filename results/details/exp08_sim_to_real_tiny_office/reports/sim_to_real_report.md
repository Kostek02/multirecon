# Sim-to-real report — exp08_sim_to_real_tiny_office

## Transfer matrix

| Component | Transfers | Notes |
| --------- | --------- | ----- |
| Scan-parse-knowledge boundary | Partial | Fixture vs live XML may differ |
| Heuristic rules | Partial | Depends on banner/service fidelity |
| Tabular Q-learning | Limited | State aliasing + fixture-trained Q |
| DQN | Limited | Requires obs_v2 + live calibration |
| Pivot abstraction | No | Not executed in live Docker range |

## Parity report

# Fixture vs live parity — tiny_office

## dmz
- offline hash: cca5c93c890c55d8
- live hash: 378ea592ced5de92
- match: False

## internal
- offline hash: cca5c93c890c55d8
- live hash: 6eef7a4d5efb92b4
- match: False


## Transfer RCA

# Transfer RCA — exp08_sim_to_real_tiny_office

## Summary comparison

| Strategy | Backend | Critical | Steps | Service cov | Redundancy | Success |
| -------- | ------- | -------- | ----- | ----------- | ---------- | ------- |
| dqn | offline_fixture | 1.0 | 9.0 | 0.75 | 0.4444 | 0.0 |
| heuristic | offline_fixture | 1.0 | 6.0 | 1.0 | 0.0 | 1.0 |
| q_learning | offline_fixture | 1.0 | 46.0 | 0.75 | 0.9348 | 0.0 |
| dqn | live | 1.0 | 9.0 | 0.75 | 0.4444 | 0.0 |
| heuristic | live | 1.0 | 6.0 | 1.0 | 0.0 | 1.0 |
| q_learning | live | 1.0 | 46.0 | 0.75 | 0.9348 | 0.0 |

## Classification

- **Heuristic:** partial transfer — critical asset found live but path degraded (6.0 steps vs 46.0 offline Q-L baseline).
- **Contributing factors:** `phantom_host_filtering`, sparse live scan ranges, heuristic R1 catalogue stopping under incomplete service coverage.

## Episode diagnostics

## Q-table state space

- States in checkpoint: 1220
- Mean actions per state: 1.59

## Q-Learning live episode

- Unseen state steps: 44
- Unique state keys: 46
- Phantom hosts filtered: 0
- Redundant actions: 43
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
