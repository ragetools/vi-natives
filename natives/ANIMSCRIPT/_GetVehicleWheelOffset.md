---
ns: ANIMSCRIPT
aliases: ["_GET_VEHICLE_WHEEL_ROTATION_SPEED"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_WHEEL_OFFSET

```c
// 0xFE9AEBD6F9FD3B0E
BOOL _GET_VEHICLE_WHEEL_OFFSET(Any* p0, Hash p1, Vector3* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x031827F0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ANIMSCRIPT::_GET_VEHICLE_WHEEL_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "finds the wheel by bone hash (helper shared with _GET_VEHICLE_WHEEL_RADIUS) and writes float +0x14 of its state, returning found; which wheel quantity +0x14 is is a guess"
}
```
