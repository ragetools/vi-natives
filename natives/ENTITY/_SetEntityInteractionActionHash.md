---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_ACTION_HASH

```c
// 0xA91FFB6553372997
void _SET_ENTITY_INTERACTION_ACTION_HASH(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13CD0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_ACTION_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int): FUN_143c271e0 -> component 0x22 (FUN_1451a3820/FUN_140a0aa60, queued add via FUN_140651480 when missing) -> FUN_1440ce560 writes +0xb60 of its record (FUN_141bffd90); the one caller passes a hash from headerdata; kept in the component-0x22 INTERACTION family of the earlier waves, sorted below _SET_ENTITY_INTERACTION_ALLOWED (7B6D)"
}
```
