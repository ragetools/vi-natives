---
ns: CAMERA
confidence: rage.tools exe-behaviour-medium
---
## _IS_IN_GAMEPLAY_CAM_VIEW_MODE

```c
// 0xBCEC04005EA61048
BOOL _IS_IN_GAMEPLAY_CAM_VIEW_MODE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD43A0",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "arg < 3, then FUN_1450a0bf0(director) == arg: the director's view mode (+0xb4 when +0xd0, 1 when +0xe0/+0xd9 force it, else +0xac); scripts call it with 0, 1, 2 in turn and call SET_FOLLOW_PED_CAM_VIEW_MODE(0) when (0) is false; sorts after 0x6BA5 and before IS_INTERPOLATING_FROM_SCRIPT_CAMS"
}
```
