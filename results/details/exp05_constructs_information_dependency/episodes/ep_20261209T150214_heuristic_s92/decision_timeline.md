# Decision timeline — ep_20261209T150214_heuristic_s92

Strategy: **heuristic** | Scenario: **information_dependency_v2** | Seed: 92

## Step 1
- **Action:** `host_discovery` dmz
- **Reward:** 39.0
- **Critical coverage:** 0.0
- **Rationale:** R4

## Step 2
- **Action:** `service_scan` dmz
- **Reward:** 32.0
- **Critical coverage:** 0.0
- **Rationale:** R3

## Step 3
- **Action:** `host_discovery` corp
- **Reward:** 29.0
- **Critical coverage:** 0.0
- **Rationale:** R4

## Step 4
- **Action:** `service_scan` corp
- **Reward:** 42.0
- **Critical coverage:** 0.0
- **Rationale:** R3

## Step 5
- **Action:** `host_discovery` ops
- **Reward:** 29.0
- **Critical coverage:** 0.0
- **Rationale:** R4

## Step 6
- **Action:** `service_scan` ops
- **Reward:** 22.0
- **Critical coverage:** 0.0
- **Rationale:** R3

## Step 7
- **Action:** `pivot` bastion01
- **Reward:** 33.0
- **Critical coverage:** 0.0
- **Rationale:** R2

## Step 8
- **Action:** `service_scan` ops
- **Reward:** 2.0
- **Critical coverage:** 0.0
- **Rationale:** R3

## Step 9
- **Action:** `host_discovery` secure
- **Reward:** -3.0
- **Critical coverage:** 0.0
- **Rationale:** R4

## Step 10
- **Action:** `host_discovery` secure
- **Reward:** 29.0
- **Critical coverage:** 1.0
- **Rationale:** R4

## Step 11
- **Action:** `service_scan` secure
- **Reward:** 27.0
- **Critical coverage:** 1.0
- **Rationale:** R3

## Step 12
- **Action:** `stop` 
- **Reward:** 0.0
- **Critical coverage:** 1.0
- **Rationale:** R1
