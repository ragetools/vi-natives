---
ns: OBJECT
confidence: rage.tools estimate low
---
## _START_DOOR_SWING_COUNTERCLOCKWISE

```c
// 0x3CE0D06D17E5230F
void _START_DOOR_SWING_COUNTERCLOCKWISE(Any p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD9080",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_START_DOOR_SWING_COUNTERCLOCKWISE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, float, bool): 0x143ae8a20 = 20EC with vfunc +0xb0; case 1 of the script helper; sorts after CLOCKWISE and before 0x5372 (_START_DOOR_SWING_FROM_COORD estimate)"
}
```
