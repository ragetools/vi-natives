---
ns: PLAYER
aliases: ["_GET_PLAYER_CHARACTER_DATA_INT"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_FITNESS_LEVEL_VALUE

```c
// 0x5E40D52A15D002D1
int _GET_PLAYER_FITNESS_LEVEL_VALUE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04500CD0",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_FITNESS_LEVEL_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142b31490: same 0x149E24FD8 character record, walks its 12-byte entry list back to the last entry whose level byte <= level and returns its int +4 (0 if none); gamemodes treats 0 as missing"
}
```
