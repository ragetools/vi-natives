---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _SET_SCRIPTED_CAM_FLAG

```c
// 0x3F742D3AE00F6D4C
void _SET_SCRIPTED_CAM_FLAG(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD88B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(cam, int flag, bool): 0x143cdccd0 validates the cam in director 0x144ee7630 (0x141dd2290) and sets/clears (flag & 1) in cam +0x354; scripts call (cam, 1, 1) after ATTACH_CAM_TO_PED_BONE(head) and after SET_CAM_FOV; only bit 0 is honoured; SCRIPTED sorts after CD53 SCRIPT_ and before SET_SECONDS_"
}
```
