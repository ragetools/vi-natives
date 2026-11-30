---
ns: PERSCHAR
aliases: ["_DECREASE_PLAYER_DIRT_LEVELS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _DECREASE_PERSCHAR_DIRT_LEVELS

```c
// 0xBC7A23E46395D471
BOOL _DECREASE_PERSCHAR_DIRT_LEVELS(Hash perscharHash, int minLevel);
```

## Parameters
* **perscharHash**:
* **minLevel**:

## Return value

## Research
```json
{
 "rva": "0x03E83A50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "finds the perschar record (table 0x1478aba10), and for each dirt-zone key (ResetPerscharDirt helper) decrements the level when above arg2 and re-stamps its times; returns true if any changed. Twin of the increasing 0x1C1C; gamemodes calls it 90 s after dismount | adjudicated (new)"
}
```
