---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHARACTER_DATA_INT

```c
// 0x5E40D52A15D002D1
int _GET_PLAYER_CHARACTER_DATA_INT(int p0, int p1);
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
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_DATA_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, int) -> int: FUN_142b31490 record in the 0x149E24FD8 table, returns +4; gamemodes treats 0 as missing for index < 2"
}
```
