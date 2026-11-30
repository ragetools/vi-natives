---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CAN_ADD_OWNED_ENTITY

```c
// 0xE53F76C4D9FAB147
BOOL _CAN_ADD_OWNED_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C05F40",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_CAN_ADD_OWNED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity) -> bool: true when the sorted 12-byte table at 0x147bc4f40 has fewer than 128 entries or already holds the entity's id. Scripts check it on physical objects before calling 0xF9190E61D22BD052(entity, 1, 1)."
}
```
