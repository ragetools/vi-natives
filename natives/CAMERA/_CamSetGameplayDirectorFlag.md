---
ns: CAMERA
confidence: rage.tools estimate low
---
## _CAM_SET_GAMEPLAY_DIRECTOR_FLAG

```c
// 0xB1C4929E3F0CECF8
void _CAM_SET_GAMEPLAY_DIRECTOR_FLAG(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCDC90",
 "calls": 161,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_CAM_SET_GAMEPLAY_DIRECTOR_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept, nothing new: bool to byte +0xa93 of gameplay director 0x1499fece8; bracket ATTACH_CAM_TO_PED_BONE..CHAL_IS_GOAL_ACTIVE has no list name taking one bool for that object"
}
```
