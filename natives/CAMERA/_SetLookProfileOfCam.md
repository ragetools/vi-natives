---
ns: CAMERA
confidence: rage.tools estimate low
---
## _SET_LOOK_PROFILE_OF_CAM

```c
// 0xDFA4DD96B0DE810E
void _SET_LOOK_PROFILE_OF_CAM(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD76E0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "CAMERA::_SET_LOOK_PROFILE_OF_CAM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (cam, int, int): 0x143cdd840 checks both ints nonzero and the cam index valid in script director 0x144ee7630 (0x141dd2290), then 0x144163ac0(cam, a, b) stores a pair at cam +0x278/+0x288 resolved through table 0x14ab5d090; scripts call it after SHAKE_CAM and before _SET_CAM_FOCUS_DISTANCE; bracket SET_LOCATION_TERTIARY_FLAG(0x8741 estimate)..SET_MILLISECONDS_; effect not identified"
}
```
