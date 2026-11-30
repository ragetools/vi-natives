---
ns: CAMERA
confidence: rage.tools estimate low
---
## _OVERRIDE_NEXT_GAMEPLAY_CAM_HEADING_AND_PITCH

```c
// 0xAE5F26A1F7F1B0E8
void _OVERRIDE_NEXT_GAMEPLAY_CAM_HEADING_AND_PITCH(float p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04460A60",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "CAMERA::_OVERRIDE_NEXT_GAMEPLAY_CAM_HEADING_AND_PITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "Wraps the heading to -pi..pi and stores it and the second float (pi/2 or 0 from scripts) at 1476d4bf4/bf8 in the switch manager block; a reader copies them into a gameplay camera"
}
```
