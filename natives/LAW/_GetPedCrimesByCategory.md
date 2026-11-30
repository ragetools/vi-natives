---
ns: LAW
aliases: ["_GET_PED_CRIMES_NEAR_PED"]
confidence: rage.tools estimate low
---
## _GET_PED_CRIMES_BY_CATEGORY

```c
// 0x5637C66490F80792
int _GET_PED_CRIMES_BY_CATEGORY(Entity p0, int p1, Entity p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03C1ACD0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "LAW::_GET_PED_CRIMES_BY_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "142082660 walks the entity's law record map (lock 1492c73e8, 0x110-byte groups), filters by category and optional ped, allocates a script array into outIds and returns the count; shares callees with _GET_PED_CRIMES_ENTRY; called (PLAYER_PED_ID,0,PLAYER_PED_ID,&arr)."
}
```
