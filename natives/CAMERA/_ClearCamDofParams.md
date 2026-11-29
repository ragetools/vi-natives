---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_CAM_DOF_PARAMS

```c
// 0x2CF00221E03938D8
void _CLEAR_CAM_DOF_PARAMS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE0D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(cam): 143cea940 finds the script-owned camera and 144166a90 deletes the object at cam +0x280 and nulls it; the call site runs _SET_CAM_DOF_PARAMS(cam, ...) in one branch and this in the other; bracket _CHAL_IS_GOAL_COMPLETE.._CLEAR_DOOR_FLAGS_REQUEST"
}
```
