---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE

```c
// 0xF5F81D30CBD8EC18
float _GET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCAAA0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, type) -> float: comp FUN_144eda820 +0x110 (the per-damage-type table _SET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE writes), FUN_143ba44a0 returns the float +0xe0+type*0xc for type<=0x12, default 1.0; getter of that shipped setter"
}
```
