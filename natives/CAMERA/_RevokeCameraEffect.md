---
ns: CAMERA
confidence: rage.tools estimate low
---
## _REVOKE_CAMERA_EFFECT

```c
// 0x4CEEDCC24AA10604
void _REVOKE_CAMERA_EFFECT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD6350",
 "calls": 247,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "CAMERA::_REVOKE_CAMERA_EFFECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: stop side (0x141dc5300, domain 3) of 0xF9D8, same ids; REVOKE sorts in every stop bracket of the family (here _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH..SET_CAM_ACTIVE_WITH_INTERP) but no member is named"
}
```
