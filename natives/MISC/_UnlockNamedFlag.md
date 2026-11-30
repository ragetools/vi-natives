---
ns: MISC
aliases: ["SET_CAM_VIEW_MODE_FOR_CONTEXT"]
confidence: rage.tools estimate low
---
## _UNLOCK_NAMED_FLAG

```c
// 0xAE2AA13AB3174218
void _UNLOCK_NAMED_FLAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD9B90",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_UNLOCK_NAMED_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "0x143cdb680 finds the 0x70-byte entry in array 0x149e250a8 whose name hash equals arg 1 and clears bit arg 2 of its mask at +0x50; coastguardstealhelis clears bits 1,4,3,6 of 0xE8E19F36; sorts after _UNLOAD_CAMERA_DATA_DICT"
}
```
