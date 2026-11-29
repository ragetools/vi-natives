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
 "estimate_evidence": "confidence:low: (float heading, float): heading wrapped to -pi..pi stored at 0x1476d4bf4, second float at 0x1476d4bf8 (switch manager block); reader 1442757d0 copies it into a camera's +0x470/+0x480/+0x1b8; scripts pass (-0.5, pi/2) and (0.91, pi/2) at mission starts; bracket OVERRIDE_LODSCALE_THIS_FRAME..PED_HAS_USE_SCENARIO_TASK, twin of 0x712B"
}
```
