---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHARACTER_DATA_ENTRY

```c
// 0x55413AD8FBD994C2
Any _GET_PLAYER_CHARACTER_DATA_ENTRY(int p0, int p1, int p2, Any* p3);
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
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_DATA_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, int, int, &found) -> pointer to a 3-cell record: FUN_142b311a0 searches the table at 0x149E24FD8 (else default DAT_149e24e30); gamemodes reads the int at byte 12 beside GET_CLOCK_*; first argument is the same character hash 0x0CDE takes; record meaning unknown"
}
```
