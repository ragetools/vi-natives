---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _HAS_ENTITY_BEEN_DAMAGED_BY_ANY_OF_TYPE

```c
// 0x7907CD4D8D69CD89
BOOL _HAS_ENTITY_BEEN_DAMAGED_BY_ANY_OF_TYPE(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0CFE0",
 "calls": 25,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, sourceMask, damageType) -> 1437ff4f0 on the damage history: mask bits 1 ped / 2 vehicle / 4 object / 8 all, bit 0x10 adds a weapon damage-type filter (1437ff3b0(weapon +0x1c, type)); 25 of 25 calls pass (PLAYER_PED_ID, 16, 0) then CLEAR_ENTITY_LAST_DAMAGE_ENTITY; sorts between DAMAGED_BY_ANY_OBJECT and _ANY_PED"
}
```
