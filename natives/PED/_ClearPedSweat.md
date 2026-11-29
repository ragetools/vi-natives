---
ns: PED
confidence: rage.tools exe-behaviour
---
## _CLEAR_PED_SWEAT

```c
// 0xEBD9415696ACCF5C
void _CLEAR_PED_SWEAT(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8440",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_145e8f480: component FUN_144e726b0 +0x374 = 0, the float SET_PED_SWEAT writes (FUN_1421444f0 stores +0x374) and _GET_PED_SWEAT (0x3EBF) reads; co-called with CLEAR_PED_BLOOD_DAMAGE/WETNESS/ENV_DIRT; sorts before CLEAR_PED_TARGET_ACTION_DISABLE_FLAG"
}
```
