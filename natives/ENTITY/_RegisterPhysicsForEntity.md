---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REGISTER_PHYSICS_FOR_ENTITY

```c
// 0x588B18CEA936D6EB
BOOL _REGISTER_PHYSICS_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C10650",
 "calls": 114,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_REGISTER_PHYSICS_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: creates components 0x21/0x22 then FUN_14509ce30(entity, 1, 1, 0); no new evidence"
}
```
