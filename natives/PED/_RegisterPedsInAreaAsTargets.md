---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_PEDS_IN_AREA_AS_TARGETS

```c
// 0x582CE5FAC780410F
void _REGISTER_PEDS_IN_AREA_AS_TARGETS(Entity p0, Vector3 p1, float p2, int p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03CD5AA0",
 "calls": 75,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "CPed, Vector3, float radius (60 at call sites), int flags (1 skips peds by state bits +0xe8, 2 filters by FUN_144e52850), bool: sphere query FUN_144f8d270, then for each other ped the calls REGISTER_TARGET makes (FUN_140e5b7d0/140e5ba30 on component 0x20045, FUN_141289ca0 on 144f20050); sorts before REGISTER_TARGET (REGISTER_TARGETS_* would sort after it)"
}
```
