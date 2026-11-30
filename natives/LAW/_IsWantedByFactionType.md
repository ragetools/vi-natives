---
ns: LAW
aliases: ["_IS_WANTED_INCIDENT_ACTIVE_FOR_TYPE"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _IS_WANTED_BY_FACTION_TYPE

```c
// 0xA2DB9D3C520E55C6
BOOL _IS_WANTED_BY_FACTION_TYPE(Ped p0, int factionType, BOOL includeChildren);
```

## Parameters
* **p0**:
* **factionType**:
* **includeChildren**:

## Return value

## Research
```json
{
 "rva": "0x03E8C6C0",
 "calls": 23,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Ped's law record slot +0x56f0+i*0x1e0 (i from type 1/2/else 0) -> incident -> its faction (+0x2b50) tested against the type, optionally via child factions. Called on the player after REPORT_POLICE_SPOTTED_PLAYER. Tests one type, not any (B). | adjudicated (A)"
}
```
