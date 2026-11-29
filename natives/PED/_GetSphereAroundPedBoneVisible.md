---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_SPHERE_AROUND_PED_BONE_VISIBLE

```c
// 0xFDAB495C21F6C315
BOOL _GET_SPHERE_AROUND_PED_BONE_VISIBLE(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCE8E0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, bone tag, float radius) -> bone position (FUN_140aaa700, else entity position) tested as a sphere of radius*0.1 against the game viewport frustum planes (DAT_14a94d9f0, FUN_144e3bfd0 at +0x5c0/+0x600); sorts between GET_SEAT_PED_IS_TRYING_TO_ENTER and _GET_STAMINA_DEPLETION_MULTIPLIER"
}
```
