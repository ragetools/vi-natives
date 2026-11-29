---
ns: ENTITY
confidence: rage.tools estimate low
---
## _IS_ENTITY_TIED_DOWN

```c
// 0x633C38B091D470EE
BOOL _IS_ENTITY_TIED_DOWN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0E540",
 "calls": 24,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_IS_ENTITY_TIED_DOWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 144de6230(ecs) gives the entity it is attached to, whose component 140548400 is asked 1440d3300(comp, entity) != 0 (holds this entity); 18 of 24 calls in saharadelivery with IS_ENTITY_ATTACHED_TO_ENTITY; bracket IS_ENTITY_STATIC..IS_ENTITY_TOUCHING_ENTITY"
}
```
