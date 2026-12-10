# Topology — `small_office`

**Small Office** — Mermaid diagrams (render in GitHub, VS Code, or Mermaid Live).


Optimal actions: **6** | Budget: **40**

## Logical topology

Hosts grouped by subnet. ★ = critical asset, ⇄ = pivot role, (dist) = distractor.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz — 10.20.1.0/24"]
        ftp01["ftp01 (dist)\n10.20.1.13"]
        jump01["jump01 ⇄\n10.20.1.12"]
        printer01["printer01 (dist)\n10.20.1.14"]
        web01["web01\n10.20.1.11"]
    end
    attacker --> dmz
    subgraph user_lan ["user_lan — 10.20.2.0/24"]
        files01["files01 ⇄\n10.20.2.30"]
        ws01["ws01\n10.20.2.21"]
        ws02["ws02\n10.20.2.22"]
    end
    subgraph server_lan ["server_lan — 10.20.3.0/24"]
        db01["db01 ★\n10.20.3.40"]
    end
    jump01 -. pivot .-> user_lan
    files01 -. pivot .-> server_lan
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef pivot fill:#bbdefb,stroke:#1565c0
    classDef distractor fill:#eeeeee,stroke:#9e9e9e,stroke-dasharray:4 4
    class jump01 pivot
    class ftp01 distractor
    class printer01 distractor
    class files01 pivot
    class db01 critical
```

## Pivot graph

Which pivot hosts unlock which subnets.

```mermaid
flowchart LR
    files01[files01] -.->|pivot| server_lan[server_lan]
    jump01[jump01] -.->|pivot| user_lan[user_lan]
```

## Oracle attack path

Numbered edges show the reference optimal reconnaissance sequence.

```mermaid
flowchart TB
    attacker[Attacker]
    subgraph dmz ["dmz"]
        ftp01["ftp01"]
        jump01["jump01"]
        printer01["printer01"]
        web01["web01"]
    end
    subgraph user_lan ["user_lan"]
        files01["files01"]
        ws01["ws01"]
        ws02["ws02"]
    end
    subgraph server_lan ["server_lan"]
        db01["db01 ★"]
    end
    attacker -->|"1 service_scan(dmz)"| dmz
    jump01 -->|"2 pivot(jump01)"| user_lan
    user_lan -->|"3 service_scan(user_lan)"| user_lan
    files01 -->|"4 pivot(files01)"| server_lan
    server_lan -->|"5 service_scan(server_lan)"| db01
    db01 -->|"6 stop"| stop_node[STOP]
    classDef critical fill:#ffccbc,stroke:#bf360c,stroke-width:2px
    classDef oracleEdge stroke:#2e7d32,stroke-width:2px
    class db01 critical
```

## Oracle step list

| Step | Action | Cost |
| ---- | ------ | ---- |
| 1 | `service_scan(dmz)` | 3 |
| 2 | `pivot(jump01)` | 2 |
| 3 | `service_scan(user_lan)` | 3 |
| 4 | `pivot(files01)` | 2 |
| 5 | `service_scan(server_lan)` | 3 |
| 6 | `stop` | 0 |
