---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _EVALUATE_EASING_CURVE

```c
// 0x9A87E367ADB62BA4
float _EVALUATE_EASING_CURVE(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD04B0",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(curve type, t) -> float: FUN_143ce3ad0 jumps to 0x145210e10, which clamps t to [0, 1] (0x145fc6ed8) and jumps through table 0x146510570 indexed by the type; literal types 3..35; used to drive rotations and particle evolutions over time; EVALUATE word chosen to sort after DOOR_SYSTEM_GET_IS_PHYSICS_LOADED and before the FIND_ trio"
}
```
