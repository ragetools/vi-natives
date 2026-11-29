---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _HAS_ENTITY_BEEN_DAMAGED_BY_ANY_ENTITY

```c
// 0x5D24D958058FF276
BOOL _HAS_ENTITY_BEEN_DAMAGED_BY_ANY_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0CF20",
 "calls": 37,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "damage history +0x370 (0x58 entries): 1437ff4e0 = 1437ff4f0(comp, 8, 0); mask bit 8 enables all three source tests (1437ff430 type byte 3 ped, 141b39710 vehicle, 14303f3f0 object) that DAMAGED_BY_ANY_PED/VEHICLE/OBJECT test singly; must sort before HAS_ENTITY_BEEN_DAMAGED_BY_ANY_OBJECT, so not HAS_ENTITY_BEEN_DAMAGED (sorts after)"
}
```
