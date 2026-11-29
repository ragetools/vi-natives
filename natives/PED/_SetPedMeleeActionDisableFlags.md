---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_MELEE_ACTION_DISABLE_FLAGS

```c
// 0x4370DDF79A0D1F61
void _SET_PED_MELEE_ACTION_DISABLE_FLAGS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9BC0",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,int array): FUN_144be0950 folds the array's values into a 64-bit mask and FUN_144be0a00 ORs it into melee component 0x2002a +0x610/+0x614, the set _SET_PED_MELEE_ACTION_DISABLE_FLAG (0x9342) sets one bit of; this handler directly follows that one and FLAG < FLAGS"
}
```
