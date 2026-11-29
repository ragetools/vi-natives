---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _ADD_ENTITY_TAG

```c
// 0xCB597BC119FC3BCE
void _ADD_ENTITY_TAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C046A0",
 "calls": 1143,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, hash): get-or-create the entity tag set FUN_1406e43d0 (creating component 0x26 if missing) and add through FUN_14121cce0, the add of the set whose read and remove are shipped _HAS_ENTITY_TAG (2E3C) and _REMOVE_ENTITY_TAG (ECD1); scripts call it as if (!_HAS_ENTITY_TAG(e, h)) CB59(e, h); bracket ADD_BLOOD_POOLS_FOR_PED < ADD_ENTITY_TAG < ADD_ENTITY_TO_ENTITY_MASK_WITH_INTENSITY"
}
```
