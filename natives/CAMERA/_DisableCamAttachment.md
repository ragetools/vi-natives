---
ns: CAMERA
aliases: ["DISABLE_CAM_DYNAMIC_EFFECT"]
confidence: rage.tools estimate low
---
## _DISABLE_CAM_ATTACHMENT

```c
// 0x9302CBE369889FFA
void _DISABLE_CAM_ATTACHMENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD0180",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "CAMERA::_DISABLE_CAM_ATTACHMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the cam (DOES_CAM_EXIST lookup), releases the 0x70-byte helper at cam+0xd0 and its sub-object, then clears the pointer; one native.cs wrapper call beside _CAM_ATTACH_TO_ENTITY_AT_CURRENT_POSITION."
}
```
