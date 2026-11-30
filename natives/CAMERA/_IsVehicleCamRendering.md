---
ns: CAMERA
confidence: rage.tools estimate low
---
## _IS_VEHICLE_CAM_RENDERING

```c
// 0x7989721DEFD1FBB7
BOOL _IS_VEHICLE_CAM_RENDERING();
```

## Return value

## Research
```json
{
 "rva": "0x03CD4BE0",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "CAMERA::_IS_VEHICLE_CAM_RENDERING",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up two camera directors (14510c780/14510c810); true when the first is rendering and +0x132 bit 2 is clear; scripts use it in place of IS_CAM_RENDERING(cam) when no scripted cam is set; which director is a guess"
}
```
