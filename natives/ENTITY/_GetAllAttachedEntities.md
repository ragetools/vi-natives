---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_ALL_ATTACHED_ENTITIES

```c
// 0x2FAA28C16C830F1C
Any _GET_ALL_ATTACHED_ENTITIES(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08AB0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_ALL_ATTACHED_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 145dab260: component 140548400 list (+0x14 count, 0x90-byte entries, id +0x58) -> script array of entity handles (140aeb590). Scripts iterate it on a vehicle and test IS_ENTITY_A_PED; what links the list is not proven"
}
```
