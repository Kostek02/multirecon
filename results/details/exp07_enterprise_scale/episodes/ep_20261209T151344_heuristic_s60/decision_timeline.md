# Decision timeline — ep_20261209T151344_heuristic_s60

Strategy: **heuristic** | Scenario: **apex_enterprise_v1** | Seed: 60

## Step 1
- **Action:** `host_discovery` dmz
- **Reward:** 49.0
- **Critical coverage:** 0.0
- **Rationale:** R4

## Step 2
- **Action:** `pivot` host02
- **Reward:** 68.0
- **Critical coverage:** 0.0
- **Rationale:** R2

## Step 3
- **Action:** `service_scan` dmz
- **Reward:** 37.0
- **Critical coverage:** 0.0
- **Rationale:** R3

## Step 4
- **Action:** `host_discovery` mgmt
- **Reward:** 49.0
- **Critical coverage:** 0.25
- **Rationale:** R4

## Step 5
- **Action:** `service_scan` mgmt
- **Reward:** 22.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 6
- **Action:** `host_discovery` vpn
- **Reward:** 9.0
- **Critical coverage:** 0.25
- **Rationale:** R4

## Step 7
- **Action:** `service_scan` vpn
- **Reward:** 47.0
- **Critical coverage:** 0.25
- **Rationale:** R3

## Step 8
- **Action:** `pivot` host07
- **Reward:** 68.0
- **Critical coverage:** 0.25
- **Rationale:** R2

## Step 9
- **Action:** `host_discovery` server
- **Reward:** 79.0
- **Critical coverage:** 0.5
- **Rationale:** R4

## Step 10
- **Action:** `pivot` host24
- **Reward:** 33.0
- **Critical coverage:** 0.5
- **Rationale:** R2

## Step 11
- **Action:** `service_scan` server
- **Reward:** 27.0
- **Critical coverage:** 0.5
- **Rationale:** R3

## Step 12
- **Action:** `service_scan` server
- **Reward:** 7.0
- **Critical coverage:** 0.5
- **Rationale:** R3

## Step 13
- **Action:** `host_discovery` db
- **Reward:** -3.0
- **Critical coverage:** 0.5
- **Rationale:** R4

## Step 14
- **Action:** `host_discovery` db
- **Reward:** 29.0
- **Critical coverage:** 0.5
- **Rationale:** R4

## Step 15
- **Action:** `service_scan` db
- **Reward:** 42.0
- **Critical coverage:** 0.75
- **Rationale:** R3

## Step 16
- **Action:** `stop` 
- **Reward:** 0.0
- **Critical coverage:** 0.75
- **Rationale:** R1
