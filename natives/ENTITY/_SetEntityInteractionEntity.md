---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_ENTITY

```c
// 0x6FE4EF4D0BD57244
void _SET_ENTITY_INTERACTION_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13F20",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, entity): FUN_143c26cd0 resolves both, gets component 0x21 of the first (FUN_1450da490) and links the second (FUN_140f98180); keysbosscleanup, with _SET_ENTITY_CARRYING_FLAG; sorts _SET_ENTITY_INTERACTION_ENABLED (BEA3) < it < _FLAGS (D2E2)"
}
```
