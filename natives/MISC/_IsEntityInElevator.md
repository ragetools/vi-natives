---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _IS_ENTITY_IN_ELEVATOR

```c
// 0x692C9A9B3B0DACE6
BOOL _IS_ENTITY_IN_ELEVATOR(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19EA0",
 "calls": 425,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "elevator name hash + entity (ped, vehicle or object only, mask 0x1c on +0x30) -> 1457edbe0: elevator instance -> car handle +0x90 -> 145112f30 -> membership of the entity in that object's list (145113050); used with IS_POINT_IN_VOLUME and GET_ENTITY_COORDS on the player"
}
```
