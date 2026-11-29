---
ns: PHYSICS
confidence: rage.tools exe-behaviour-medium
---
## _GET_MATERIAL_ID_FROM_BOUND_HANDLE

```c
// 0xCF03D2E7BBA90DD6
Any _GET_MATERIAL_ID_FROM_BOUND_HANDLE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04952B20",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_144953240 decodes the 64-bit handle (index/generation checked against the physics-level table DAT_14abbf348+0x28, 3030 xrefs; bits 32-47 child bound, -2 = none, taken when the bound's type byte is 6; bits 48-63 part, -1 -> 0) and returns bound vtable+0x48(part); script passes p.f_8.BoundHandle(...) into the f_28 slot of the query 0x3CF3A8C6822394F8 takes; that +0x48 is GetMaterialId is inferred from the (part) argument, not proved"
}
```
