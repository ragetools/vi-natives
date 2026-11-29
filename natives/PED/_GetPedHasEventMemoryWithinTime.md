---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_HAS_EVENT_MEMORY_WITHIN_TIME

```c
// 0x8576510E08CD8533
BOOL _GET_PED_HAS_EVENT_MEMORY_WITHIN_TIME(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCC9F0",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, type, ms) -> bool: intel FUN_144f3aef0 +0x4d0, time = FUN_14068e100(type), true when nonzero and now (DAT_14abbef40) - time < ms; types 0,1,3,45,88,90,92,97 with 500..45000 ms; 0x9F5C is the untimed test; noun from RDR2"
}
```
