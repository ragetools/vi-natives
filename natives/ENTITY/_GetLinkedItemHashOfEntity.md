---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_LINKED_ITEM_HASH_OF_ENTITY

```c
// 0x3BFBC0CDD9318DB2
int _GET_LINKED_ITEM_HASH_OF_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B790",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_LINKED_ITEM_HASH_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> world-item component 144fa4e80 +0x208 (int hash); the caller returns unless it equals 0x4806CCCA, beside DECOR_SET_INT; same component as _IS_WORLD_ITEM_ATTACHED/_BUSY"
}
```
