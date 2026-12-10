# Decision timeline — ep_20261209T151342_heuristic_s41

Strategy: **heuristic** | Scenario: **apex_enterprise_v1** | Seed: 41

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
- **Reward:** 29.0
- **Critical coverage:** 0.25
- **Rationale:** R4

## Step 7
- **Action:** `pivot` host07
- **Reward:** 68.0
- **Critical coverage:** 0.25
- **Rationale:** R2

## Step 8
- **Action:** `service_scan` vpn
- **Reward:** 12.0
- **Critical coverage:** 0.25
- **Rationale:** R3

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
- **Reward:** 39.0
- **Critical coverage:** 0.75
- **Rationale:** R4

## Step 14
- **Action:** `service_scan` db
- **Reward:** 12.0
- **Critical coverage:** 0.75
- **Rationale:** R3

## Step 15
- **Action:** `service_scan` db
- **Reward:** 17.0
- **Critical coverage:** 0.75
- **Rationale:** R3

## Step 16
- **Action:** `stop` 
- **Reward:** 0.0
- **Critical coverage:** 0.75
- **Rationale:** R1
