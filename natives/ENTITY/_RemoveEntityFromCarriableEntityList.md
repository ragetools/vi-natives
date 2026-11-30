---
ns: ENTITY
aliases: ["_REMOVE_ENTITY_FROM_ENTITY_IGNORE_LIST"]
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_FROM_CARRIABLE_ENTITY_LIST

```c
// 0x59133F0C1378BF4F
void _REMOVE_ENTITY_FROM_CARRIABLE_ENTITY_LIST(Entity p0, Entity p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C10EF0",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "ENTITY::_REMOVE_ENTITY_FROM_CARRIABLE_ENTITY_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "Gets a component of the first entity, finds the second in its handle list (+0x58, count +0x14), marks dirty and releases the slot; robberbankjob loops _GET_CARRIABLE_ENTITY_LIST_FROM_PED items through it."
}
```
