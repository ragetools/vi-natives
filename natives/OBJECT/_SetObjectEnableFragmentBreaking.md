---
ns: OBJECT
aliases: ["_SET_OBJECT_CAN_BREAK"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_ENABLE_FRAGMENT_BREAKING

```c
// 0x0FF370C83441E757
void _SET_OBJECT_ENABLE_FRAGMENT_BREAKING(Object p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17190",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_ENABLE_FRAGMENT_BREAKING",
 "estimate_confidence": "low",
 "estimate_evidence": "Object component (144dd11e0, same flag word as _SET_OBJECT_KICKABLE) +0x304 bit31 = toggle; one call clears it after DETACH_ENTITY beside _SET_OBJECT_BREAK_SCALE(0) and _UNLATCH_OBJECT_JOINT; breakage meaning a guess"
}
```
