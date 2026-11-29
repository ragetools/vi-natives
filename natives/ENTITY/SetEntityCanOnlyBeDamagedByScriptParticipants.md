---
ns: ENTITY
confidence: rage.tools exe-behaviour+list-medium
---
## SET_ENTITY_CAN_ONLY_BE_DAMAGED_BY_SCRIPT_PARTICIPANTS

```c
// 0xBEA94C66007C50AC
void SET_ENTITY_CAN_ONLY_BE_DAMAGED_BY_SCRIPT_PARTICIPANTS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C133D0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "GTA V ENTITY::SET_ENTITY_CAN_ONLY_BE_DAMAGED_BY_SCRIPT_PARTICIPANTS(Entity, BOOL): the handler is an empty stub (lock, unlock, nothing else), as a network-only native would be; 3 cells fit; it is the only list name in SET_ENTITY_CAN_BE_TARGETED_WITHOUT_LOS.._SET_ENTITY_CARRYING_FLAG taking (Entity, BOOL) (CAN_ONLY_BE_DAMAGED_BY_ENTITY and CANT_CAUSE_COLLISION_DAMAGED_ENTITY take two entities)",
 "scripthook_vi_guess": "SET_ENTITY_CAN_ONLY_BE_DAMAGED_BY_SCRIPT_PARTICIPANTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
