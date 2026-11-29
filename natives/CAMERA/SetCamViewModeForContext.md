---
ns: CAMERA
confidence: rage.tools estimate medium
---
## SET_CAM_VIEW_MODE_FOR_CONTEXT

```c
// 0xAE2AA13AB3174218
void SET_CAM_VIEW_MODE_FOR_CONTEXT(int p0, int p1);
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
 "estimate": "CAMERA::SET_CAM_VIEW_MODE_FOR_CONTEXT",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SUBTRACT_FROM_SECONDS_SINCE_BASE_YEAR < SUBTRACT_SECONDS_FROM_SECONDS_SINCE_BASE_YEAR < TRANSLATE_SECONDS_SINCE_BASE_YEAR < UNLOAD_CAMERA_DATA_DICT < SET_CAM_VIEW_MODE_FOR_CONTEXT < UNREGISTER_DOOR_FLAG_CHANGED_HANDLER < UNREGISTER_DOOR_OPEN_RATIO_HANDLER < WORLD_STATE_IS_VALID < GET_PED_DEFENSIVE_AREA_POSITION; "
}
```
