---
ns: PLAYER
aliases: ["_GET_PLAYER_CHARACTER_DATA_TIMED_ENTRY"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_FITNESS_TABLE_ENTRY_BY_LEVELS

```c
// 0x2F989D7004B07C3F
Any _GET_PLAYER_FITNESS_TABLE_ENTRY_BY_LEVELS(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04500DF0",
 "calls": 14,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_FITNESS_TABLE_ENTRY_BY_LEVELS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142b312c0 searches another record set of the 0x149E24FD8 character record, default 0x149e24e18; gamemodes, after setting a \"weight\" parameter, writes its int +12 with _SET_CHARACTER_STAT_VALUE(stat 14)"
}
```
