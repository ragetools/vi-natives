---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_POSITION_IN_FRONT_OF_PED

```c
// 0xEF631C3EEEA7FB66
Vector3 _GET_POSITION_IN_FRONT_OF_PED(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCE310",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "(ped, float dist) -> Vector3: bone 0x8133DE19 matrix (FUN_144f60d10, else root), horizontal forward row normalised, times dist, plus the bone position (FUN_1421451c0); scripts pass 1.0 and 0.5"
}
```
