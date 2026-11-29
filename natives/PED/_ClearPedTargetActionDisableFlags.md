---
ns: PED
confidence: rage.tools exe-behaviour
---
## _CLEAR_PED_TARGET_ACTION_DISABLE_FLAGS

```c
// 0x0C6A7F2CD96BA89A
void _CLEAR_PED_TARGET_ACTION_DISABLE_FLAGS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC8510",
 "calls": 63,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, int array): FUN_144be0120(ped,array,0) clears every listed bit of the +0x620 set of component 0x2002a, the set of SET/CLEAR_PED_TARGET_ACTION_DISABLE_FLAG; call sites pass new int[1]{8}; plural sorts right after CLEAR_PED_TARGET_ACTION_DISABLE_FLAG"
}
```
