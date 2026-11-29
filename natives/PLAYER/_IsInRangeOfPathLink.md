---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_IN_RANGE_OF_PATH_LINK

```c
// 0xE05F82BA56E21D23
BOOL _IS_IN_RANGE_OF_PATH_LINK(Vector3 p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502D30",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_IN_RANGE_OF_PATH_LINK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vector, bool) -> bool: FUN_1454ada80 takes the y range coord.y +- constants (FUN_1454adb30) and walks the DAT_14a951d08 lists; scripts use it as the alternative to a valid road node (IS_VEHICLE_NODE_ID_VALID, node flags <= 1 or 11)"
}
```
