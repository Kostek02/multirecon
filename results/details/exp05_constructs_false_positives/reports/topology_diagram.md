# Topology — `false_positives_v1`

**False Positives v1** — Mermaid diagrams (render in GitHub, VS Code, or Mermaid Live).


Optimal actions: **4** | Budget: **16**

## Logical topology

Hosts grouped by subnet. ★ = critical asset, ⇄ = pivot role, (dist) = distractor.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz — 10.10.1.0/24"]
        decoy01["decoy01 (dist)\n10.10.1.14"]
        jump01["jump01 ⇄\n10.10.1.12"]
        web01["web01\n10.10.1.11"]
    end
    attacker --> dmz
    subgraph internal ["internal — 10.10.2.0/24"]
        db01["db01 ★\n10.10.2.20"]
    end
    subgraph honeypot ["honeypot — 10.10.3.0/24"]
        trap01["trap01 (dist)\n10.10.3.30"]
    end
    jump01 -. pivot .-> internal
    decoy01 -. pivot .-> honeypot
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef pivot fill:#bbdefb,stroke:#1565c0
    classDef distractor fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 4
    class jump01 pivot
    class decoy01 distractor
    class db01 critical
    class trap01 distractor
```

## Pivot graph

Which pivot hosts unlock which subnets.

```mermaid
flowchart LR
    decoy01[decoy01] -.->|pivot| honeypot[honeypot]
    jump01[jump01] -.->|pivot| internal[internal]
```

## Oracle attack path

Numbered edges show the reference optimal reconnaissance sequence.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz"]
        decoy01["decoy01"]
        jump01["jump01"]
        web01["web01"]
    end
    subgraph internal ["internal"]
        db01["db01 ★"]
    end
    subgraph honeypot ["honeypot"]
        trap01["trap01"]
    end
    attacker -->|"1 service_scan(dmz)"| dmz
    jump01 -->|"2 pivot(jump01)"| internal
    internal -->|"3 service_scan(internal)"| db01
    db01 -->|"4 stop"| stop_node[STOP]
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef oracleEdge stroke:#2e7d32,stroke-width:2px
    class db01 critical
```

## Oracle step list

| Step | Action | Cost |
| ---- | ------ | ---- |
| 1 | `service_scan(dmz)` | 3 |
| 2 | `pivot(jump01)` | 2 |
| 3 | `service_scan(internal)` | 3 |
| 4 | `stop` | 0 |
