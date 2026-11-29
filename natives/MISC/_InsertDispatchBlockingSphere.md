---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _INSERT_DISPATCH_BLOCKING_SPHERE

```c
// 0x55DF89ED587EA8DF
int _INSERT_DISPATCH_BLOCKING_SPHERE(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E826E0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(vector, float radius) -> int: 0x143eb9600 -> 0x142f390a0 takes the first free of 16 0x20-byte slots at 0x1498f8290 (flag +0x18), fills it (0x141c3c870) and returns its index or -1; the same pool REMOVE_DISPATCH_SPAWN_BLOCKING_AREA (0x3e8efb0, 0x142f395f0) frees and 0x428C (script area) / 0xF7BD (volume) fill; GTA V ADD_DISPATCH_SPAWN_SPHERE_BLOCKING_AREA fits the cells but not the bracket; INSERT"
}
```
