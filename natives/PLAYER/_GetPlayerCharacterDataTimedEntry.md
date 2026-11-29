---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHARACTER_DATA_TIMED_ENTRY

```c
// 0x2F989D7004B07C3F
Any _GET_PLAYER_CHARACTER_DATA_TIMED_ENTRY(int p0, int p1, int p2, Any* p3);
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
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_DATA_TIMED_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, int, &found) -> pointer: FUN_142b312c0 searches the second record set of 0x149E24FD8 (default DAT_149e24e18); its int at byte 12 is written with 0xC9441974E6FA0BD7(player id from 0x0CDE, 14, value)"
}
```
