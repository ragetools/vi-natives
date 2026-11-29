---
ns: CAMERA
confidence: rage.tools estimate low
---
## _FORCE_CINEMATIC_CAM_THIS_UPDATE

```c
// 0xD505EC79F6B13A40
void _FORCE_CINEMATIC_CAM_THIS_UPDATE(BOOL p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD0890",
 "calls": 130,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "CAMERA::_FORCE_CINEMATIC_CAM_THIS_UPDATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept; checked FORCE_CINEMATIC_RENDERING_THIS_UPDATE (fits the bracket DOOR_SYSTEM_GET_IS_PHYSICS_LOADED.._FORCE_GAMEPLAY_CAM_HEADING_LIMITS and the per-call +0x3f6|=0x40 this-update pattern) but the object 0x1498c1478 (FUN_144e761d0) is not the one IS_CINEMATIC_CAM_RENDERING / STOP_CINEMATIC_CAM_SHAKING use (FUN_144e76200 interface), and it takes two bools"
}
```
