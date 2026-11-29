---
ns: CAMERA
confidence: rage.tools estimate medium
---
## _REACTIVATE_PED_HEADSHOT_EXECUTE_SLOWCAM

```c
// 0x11C1E06D679085AE
void _REACTIVATE_PED_HEADSHOT_EXECUTE_SLOWCAM(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD58A0",
 "calls": 105,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "CAMERA::_REACTIVATE_PED_HEADSHOT_EXECUTE_SLOWCAM",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among POINT_CAM_AT_ENTITY < POINT_CAM_AT_PED_BONE < REGISTER_HATED_TARGETS_AROUND_PED < REGISTER_HATED_TARGETS_IN_AREA < REACTIVATE_PED_HEADSHOT_EXECUTE_SLOWCAM < REGISTER_TARGET < RELEASE_PED_VISIBILITY_TRACKING < REMOVE_PED_DEFENSIVE_AREA < REMOVE_TARGET; "
}
```
