---
ns: STREAMING
confidence: rage.tools exe-ghidra-consensus-3
---
## _UPDATE_SCRIPTED_STREAMING_FRUSTUM

```c
// 0x719237E0C685CB26
void _UPDATE_SCRIPTED_STREAMING_FRUSTUM(BOOL p0, BOOL p1, Vector3 pos, Vector3 dir, Vector3 up, float fov);
```

## Parameters
* **p0**:
* **p1**:
* **pos**:
* **dir**:
* **up**:
* **fov**:

## Research
```json
{
 "rva": "0x03CD9E00",
 "calls": 2,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "0x143cdb250 maps pos to a world grid cell, fov -1 defaults to the director +0x1d0, each bool forwards (pos, v1, v2, fov) to one of two systems; scripts pass entity coords and GET_CAM_FOV | third blind reading agrees: _UPDATE_SCRIPTED_STREAMING_FOCUS"
}
```
