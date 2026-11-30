---
ns: OBJECT
confidence: rage.tools exe-ghidra-medium
---
## _START_DOOR_SWING_COUNTERCLOCKWISE

```c
// 0x3CE0D06D17E5230F
void _START_DOOR_SWING_COUNTERCLOCKWISE(Any door, float speed, BOOL toggle);
```

## Parameters
* **door**:
* **speed**:
* **toggle**:

## Research
```json
{
 "rva": "0x03CD9080",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(door, float, bool): twin of 20EC using door helper vfunc +0xb0 instead of +0xa8 for the swing direction; case 1 of the script door-swing switch.",
 "estimate": "OBJECT::_START_DOOR_SWING_COUNTERCLOCKWISE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id, float, bool): 0x143ae8a20 = 20EC with vfunc +0xb0; case 1 of the script helper; sorts after CLOCKWISE and before 0x5372 (_START_DOOR_SWING_FROM_COORD estimate)"
}
```
