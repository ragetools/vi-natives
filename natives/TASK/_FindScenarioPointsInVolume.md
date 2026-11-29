---
ns: TASK
confidence: rage.tools exe-behaviour-medium
---
## _FIND_SCENARIO_POINTS_IN_VOLUME

```c
// 0xD0C86B82471DEC2F
void _FIND_SCENARIO_POINTS_IN_VOLUME(int p0, Any* p1, unsigned int p2, BOOL p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x0445D890",
 "calls": 5,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "same as 654F but the shape is a volume (1415a98f0, bounds vfunc +0x68, point test +0xb0); scripts create the volume with _CREATE_VOLUME_BY_HASH first and use the points with TASK_USE_SCENARIO_POINT; AREA < VOLUME matches address order"
}
```
