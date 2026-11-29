---
ns: CAMERA
confidence: rage.tools estimate low
---
## _INVOKE_CAMERA_EFFECT

```c
// 0xF9D89F596FC8A650
void _INVOKE_CAMERA_EFFECT(int p0, int p1, int p2, int p3, int p4, BOOL p5, int p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x03CD38F0",
 "calls": 243,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "CAMERA::_INVOKE_CAMERA_EFFECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: start side of manager 0x14a9ec928 (0x141dc53d0, domain 3); the other start/stop pairs (ped 0x72B0/0x0B8F after INSTANTLY_FILL_PED_POPULATION, stops 0xB715/0x0A7E after _REVIVE_PERSCHAR; player 0x4541 before _IS_INTERACTION_GROUP_VALID, stop 0x1F8E after RESET_PLAYER_INPUT_GAIT) are all unnamed; request ids resolve to credits, introprologue, couchloader, com_sfh_mvfn, so the n"
}
```
