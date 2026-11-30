---
ns: CAMERA
aliases: ["_OVERRIDE_GAMEPLAY_CAM_HEADING_AFTER_SWITCH"]
confidence: rage.tools estimate low
---
## _OVERRIDE_GAMEPLAY_CAM_HEADING_AND_PITCH_AFTER_SWITCH

```c
// 0x712B37120B6C799B
void _OVERRIDE_GAMEPLAY_CAM_HEADING_AND_PITCH_AFTER_SWITCH(float p0, float p1);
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
 "estimate": "CAMERA::_OVERRIDE_GAMEPLAY_CAM_HEADING_AND_PITCH_AFTER_SWITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "Wraps the heading to -pi..pi and stores it and the second float at 1476d4cc4/cc8 inside the player switch manager block, read by camera code; one gamemodes call"
}
```
