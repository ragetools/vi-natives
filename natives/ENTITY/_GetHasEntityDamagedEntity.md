---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_HAS_ENTITY_DAMAGED_ENTITY

```c
// 0x6A3DF5ED54C0F230
BOOL _GET_HAS_ENTITY_DAMAGED_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCAED0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(attacker, victim) -> bool: the victim must be a vehicle, ped or object (type mask 0x1c), its damage component FUN_1451e6790 +0x10 is searched for the attacker (FUN_1403d1e90); called (entity, player ped); sorts GET_GROUP_SIZE < it < 0x9F5C"
}
```
