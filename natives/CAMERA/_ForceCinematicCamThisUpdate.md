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
 "estimate_evidence": "Sets a this-update bit (+0x3f6 |= 0x40) on camera manager 0x1498c1478; called beside _FORCE_GAMEPLAY_CAM_HEADING_LIMITS, 130 calls."
}
```
