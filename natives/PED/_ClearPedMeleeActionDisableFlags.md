---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PED_MELEE_ACTION_DISABLE_FLAGS

```c
// 0x9DE5C2D4763927E9
void _CLEAR_PED_MELEE_ACTION_DISABLE_FLAGS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC7FB0",
 "calls": 90,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, script int array): FUN_144be0950 ORs each array value into a 64-bit mask, FUN_144be0a00(ped,mask,0) clears it from +0x610/+0x614 of component 0x2002a, the set of shipped _SET_PED_MELEE_ACTION_DISABLE_FLAG; plural of 0x5117488EEC420EA9 (single clear, the handler before it); call sites pass new int[] arrays; sorts after ..._FLAG, before CLEAR_PED_MIN_MOVE_BLEND_RATIO"
}
```
