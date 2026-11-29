---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_DOOR_CONFIG

```c
// 0xC42EE9A73E81C1EC
void _SET_DOOR_CONFIG(Any p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD6C60",
 "calls": 132,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_CONFIG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: door + hash (0x8D25C381, 0x432DBE4B or 0; unresolved) -> table 0x147c22960 entry, stores +0x107 = arg3 and +0x106; sorts before shipped _SET_DOOR_FLAG (0x3cd6d50), consistent with SET_DOOR_C; meaning of the setting unknown"
}
```
