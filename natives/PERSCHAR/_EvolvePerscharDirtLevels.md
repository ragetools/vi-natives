---
ns: PERSCHAR
aliases: ["_EVOLVE_PLAYER_DIRT_LEVELS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _EVOLVE_PERSCHAR_DIRT_LEVELS

```c
// 0x1C1C58030AAA1665
BOOL _EVOLVE_PERSCHAR_DIRT_LEVELS(Hash perscharHash, int interval, int p2);
```

## Parameters
* **perscharHash**:
* **interval**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E83FA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "same perschar record as 0xBC7A; per dirt-zone key, if level<5 and elapsed>=interval increments the level, re-stamps it and pushes it through _SET_PERSCHAR_DIRT_ZONE_LEVEL's callee 0x142771f40; returns true if any changed. Script passes 86400+x | adjudicated (new)"
}
```
