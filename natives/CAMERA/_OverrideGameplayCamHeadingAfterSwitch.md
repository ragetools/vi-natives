---
ns: CAMERA
confidence: rage.tools estimate low
---
## _OVERRIDE_GAMEPLAY_CAM_HEADING_AFTER_SWITCH

```c
// 0x712B37120B6C799B
void _OVERRIDE_GAMEPLAY_CAM_HEADING_AFTER_SWITCH(float p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044609C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "CAMERA::_OVERRIDE_GAMEPLAY_CAM_HEADING_AFTER_SWITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float heading, float): heading wrapped to -pi..pi stored at 0x1476d4cc4, second float at 0x1476d4cc8, inside the player switch manager block 0x1476d4a40; read by camera code 144273bf0/144274e80; gamemodes passes the destination heading/pitch right after starting the 0x0D8A switch; bracket N..OVERRIDE_LODSCALE_THIS_FRAME, words invented"
}
```
