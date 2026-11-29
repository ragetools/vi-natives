---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_FROM_ENTITY_IGNORE_LIST

```c
// 0x59133F0C1378BF4F
void _REMOVE_ENTITY_FROM_ENTITY_IGNORE_LIST(Entity p0, Entity p1, BOOL p2);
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
 "estimate": "ENTITY::_REMOVE_ENTITY_FROM_ENTITY_IGNORE_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, entity, BOOL) -> 143c29b60: component 140548400 of the first entity, 1440d3df0(component, second, BOOL) removes the second from its handle list (+0x58, count +0x14); scripts loop over a list of entities with BOOL 0 or 1; list meaning guessed, must sort before _REMOVE_ENTITY_FROM_ENTITY_MASK"
}
```
