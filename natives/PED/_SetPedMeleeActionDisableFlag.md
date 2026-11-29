---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_PED_MELEE_ACTION_DISABLE_FLAG

```c
// 0x934298353F8068EE
void _SET_PED_MELEE_ACTION_DISABLE_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9B60",
 "calls": 457,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, flag): FUN_141b2d7b0(ped, flag, 1) sets bit flag in the 64-bit set +0x610 of component 0x2002a (FUN_144eda700, dirty bit 0xf); new: the sibling set +0x620 of the same component, written by the identical helper FUN_141a0d330, is shipped as CLEAR_PED_TARGET_ACTION_DISABLE_FLAG (0xE938), so the family is RDR2's ACTION_DISABLE_FLAG pair; plain SET_PED_ACTION_DISABLE_FLAG cannot sort in SET_PED_M"
}
```
