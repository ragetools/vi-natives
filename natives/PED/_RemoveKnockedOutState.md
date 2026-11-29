---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_KNOCKED_OUT_STATE

```c
// 0x604D19A4CFF22B27
void _REMOVE_KNOCKED_OUT_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD3F60",
 "calls": 44,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "ped -> FUN_144be5a30: only when the health state is 4 (FUN_144e71090), FUN_142b82940 clears component 0x15 (FUN_145049640) flags (+0x10 mask 0xfffffebfbfffffff, +0x18 bit 0, counter +0x20 -> +0x120) then FUN_141fc7960(ped, 0); called with WAS_PED_KNOCKED_OUT, RESURRECT_PED, SET_ENTITY_HEALTH"
}
```
