---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_A_DOOR_ID

```c
// 0xFE4F0AC3A113154B
BOOL _IS_A_DOOR_ID(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD37E0",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_A_DOOR_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: returns id != 0 (FUN_140686700 lookup made, result unused); scripts test _GET_DOOR_FROM_HASH(h) with it before _SET_DOOR_OPEN_RATIO and the door flag struct; must sort before IS_CAM_ACTIVE, so IS_DOOR_* is ruled out and the word is forced"
}
```
