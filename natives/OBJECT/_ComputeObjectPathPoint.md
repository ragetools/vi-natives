---
ns: OBJECT
aliases: ["_COMPUTE_OBJECT_PATH_TRANSFORM_AT_DISTANCE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _COMPUTE_OBJECT_PATH_POINT

```c
// 0xFCE6DF4CC56FA9C8
Any _COMPUTE_OBJECT_PATH_POINT(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value
Returns 10 cells.

## Research
```json
{
 "rva": "0x04C12850",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 10,
 "evidence": "Takes an object and a float, returns a 10-cell struct (two vec3 slots at [2,3],[6,7]); script steps the float in a loop sampling points then ground-z tests them. | third blind reading agrees: _COMPUTE_OBJECT_PATH_POINT"
}
```
