---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_ENTITY_PED_IS_INTERACTING_WITH

```c
// 0x060CE1CFB5EC3AE0
Entity _GET_ENTITY_PED_IS_INTERACTING_WITH(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCABB0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "motion comp FUN_144d9f7c0 +0x1dc0 -> entity id, else id from FUN_142fd77b0 in ped pool, returned as script ref; scripts compare it with tagged peds and _GET_PARTNER_PED | third blind reading agrees: _GET_ENTITY_PED_IS_INTERACTING_WITH"
}
```
