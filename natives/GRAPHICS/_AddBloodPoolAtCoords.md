---
ns: GRAPHICS
aliases: ["_ADD_BLOOD_POOL"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_BLOOD_POOL_AT_COORDS

```c
// 0x59FEB2B005D13387
void _ADD_BLOOD_POOL_AT_COORDS(Vector3 p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C04360",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Default-params blood pool at coords via the shared adder 1457c46d0; scripts pass GET_PED_BONE_COORDS. Plain ADD_BLOOD_POOL is a prefix of ADD_BLOOD_POOLS_FOR_PED and would sort after it, but this handler lies before it"
}
```
