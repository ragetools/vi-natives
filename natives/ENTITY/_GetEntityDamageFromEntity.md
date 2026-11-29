---
ns: ENTITY
confidence: rage.tools exe-behaviour
---
## _GET_ENTITY_DAMAGE_FROM_ENTITY

```c
// 0xD13F5B71C9A1B7B0
float _GET_ENTITY_DAMAGE_FROM_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C09D80",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, source entity) -> float: 143c30a30: component 1451e6790 +0x10 history, 1418e0280 sums float +0x34 of every 0x58-byte entry (count +0x370) whose source +8 is the second entity (the damage history CLEAR_ENTITY_LAST_DAMAGE_ENTITY resets); scripts compare with 25.0/200.0/5.0 for PLAYER_PED_ID; bracket GET_ENTITY_COORDS.._GET_ENTITY_FACTION"
}
```
