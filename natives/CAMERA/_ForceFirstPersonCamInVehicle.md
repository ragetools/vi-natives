---
ns: CAMERA
confidence: rage.tools estimate low
---
## _FORCE_FIRST_PERSON_CAM_IN_VEHICLE

```c
// 0x3D071693B6654C41
void _FORCE_FIRST_PERSON_CAM_IN_VEHICLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD08F0",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_FORCE_FIRST_PERSON_CAM_IN_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): sets bit 5 of +0x3f7 on object DAT_1498c1478 (FUN_144e761d0), whose +0x3f6 the neighbour 0xD505EC79F6B13A40 sets; scripts set it when the player is not on foot and clear it on exit; bracket 0xD505.._FORCE_GAMEPLAY_CAM_HEADING_LIMITS; meaning of the bit a guess"
}
```
