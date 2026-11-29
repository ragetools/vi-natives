---
ns: STREAMING
confidence: rage.tools estimate low
---
## _UPDATE_SCRIPTED_STREAMING_FRUSTUM

```c
// 0x719237E0C685CB26
void _UPDATE_SCRIPTED_STREAMING_FRUSTUM(BOOL p0, BOOL p1, Vector3 p2, Vector3 p3, Vector3 p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03CD9E00",
 "calls": 2,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "STREAMING::_UPDATE_SCRIPTED_STREAMING_FRUSTUM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool, bool, vector pos, vector, vector, float fov): 0x143cdb250 maps pos to a grid cell (0x144dece80), defaults fov -1 to script director +0x1d0, then the first bool sends (pos, v1, v2, fov) to 0x143108cc0 and the second to 0x143b6c4f0; scripts pass (1, 0 or 1, coords, 0, 0, 50.0 or GET_CAM_FOV); the two systems were not identified"
}
```
