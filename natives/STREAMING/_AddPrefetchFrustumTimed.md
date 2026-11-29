---
ns: STREAMING
confidence: rage.tools exe-behaviour-medium
---
## _ADD_PREFETCH_FRUSTUM_TIMED

```c
// 0x56DA22EEE710CD38
void _ADD_PREFETCH_FRUSTUM_TIMED(Vector3 p0, Vector3 p1, float p2, float p3, float p4, float p5);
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
 "rva": "0x03C04CA0",
 "calls": 9,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(pos, dir, fov, near, far, seconds): 143c38390 copies the camera frame (DAT_1499fecd8+0x470, 0x730 bytes), sets the frustum (1451d15d0), clamps the last arg to 60 s *1000 and registers it with 141ab1c10, the registry 0x1901 (frustum with a handle, configured by 0xCA35) uses; scripts aim it at a location ahead of a cut; sorts before 1901 (suffix before base)"
}
```
