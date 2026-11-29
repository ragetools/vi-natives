---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_WEAPON_A_SHORTARM

```c
// 0x0F57373710CB6546
BOOL _IS_WEAPON_A_SHORTARM(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8AEF0",
 "calls": 63,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(weaponHash)->bool: 145e8bac0 = info+0x348 bit 0x10 (or +0x34c bit 0x20) and NOT +0x348 bit 10; _IS_WEAPON_A_LONGARM (0x...AE90, just before) is the same test WITH bit 10; GTA VI says SHORTARM (GET_BEST_PED_SHORTARM_GUID); sorts A_LONGARM < A_SHORTARM < BINOCULARS"
}
```
