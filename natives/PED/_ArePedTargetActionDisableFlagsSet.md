---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _ARE_PED_TARGET_ACTION_DISABLE_FLAGS_SET

```c
// 0x6598E15722018E76
BOOL _ARE_PED_TARGET_ACTION_DISABLE_FLAGS_SET(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC6CB0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, int[]) -> bool: 144bef3d0: same component, true when every listed index is set in the bitset +0x620 that SET/CLEAR_PED_TARGET_ACTION_DISABLE_FLAG and _CLEAR_PED_TARGET_ACTION_DISABLE_FLAGS write; MELEE < TARGET matches handler order"
}
```
