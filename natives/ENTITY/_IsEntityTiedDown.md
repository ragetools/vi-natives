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
 "estimate_evidence": "(entity) -> 144de6230 gives the entity it is attached to; that parent's component (140548400) holds a 0x90-stride list searched for this entity. 18 of 24 calls in saharadelivery on cargo; keysbosscleanup deletes the object when true. Noun a guess."
}
```
