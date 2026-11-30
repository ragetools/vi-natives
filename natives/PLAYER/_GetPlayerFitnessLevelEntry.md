---
ns: PLAYER
aliases: ["_GET_PLAYER_CHARACTER_DATA_ENTRY"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_FITNESS_LEVEL_ENTRY

```c
// 0x55413AD8FBD994C2
Any _GET_PLAYER_FITNESS_LEVEL_ENTRY(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x04500C70",
 "calls": 88,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_FITNESS_LEVEL_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142b311a0 finds the character record in table 0x149E24FD8, picks one of 4 lists by track (0..3), returns entry index (stride 0x18) else default 0x149e24e30, found flag out; gamemodes reads the threshold int at +12 with the character hash"
}
```
