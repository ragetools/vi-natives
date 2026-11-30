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
 "estimate_evidence": "Sets bit 5 of +0x3f7 on camera object 0x1498c1478 (neighbour D505 sets +0x3f6); scripts set it when the player is not on foot and clear it on exit."
}
```
