---
ns: ANIMSCRIPT
confidence: rage.tools estimate low
---
## _GET_VEHICLE_WHEEL_ROTATION_SPEED

```c
// 0xFE9AEBD6F9FD3B0E
BOOL _GET_VEHICLE_WHEEL_ROTATION_SPEED(Any* p0, unsigned int p1, Any* p2);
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
 "estimate": "ANIMSCRIPT::_GET_VEHICLE_WHEEL_ROTATION_SPEED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, wheel bone hash, &float) -> bool: 141fffaa0 finds the wheel by bone hash (14515d910 component +0x94/+0x98, 1400bc200) and reads float +0x14 of its +0x1188 state (static default if null); _GET_VEHICLE_WHEEL_RADIUS uses the same lookup; animscript multiplies it by dt; that +0x14 is a speed is a guess; block unsorted"
}
```
