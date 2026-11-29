---
ns: OBJECT
confidence: rage.tools estimate low
---
## _START_DOOR_SWING_CLOCKWISE

```c
// 0x20EC7702F599BCE0
void _START_DOOR_SWING_CLOCKWISE(Any p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD9020",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_START_DOOR_SWING_CLOCKWISE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, float, bool): 0x143ae89b0 picks the direction with vfunc +0xa8 of the door archetype helper (0x144fbe040) then 0x143ae74d0 mode 6; case 2 of the script helper; twin 3CE0 uses vfunc +0xb0; which of the two is clockwise is a guess"
}
```
