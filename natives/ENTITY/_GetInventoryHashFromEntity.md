---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_INVENTORY_HASH_FROM_ENTITY

```c
// 0x083361F73537FD2C
int _GET_INVENTORY_HASH_FROM_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BE810",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_INVENTORY_HASH_FROM_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f6190: dynamic entity -> FUN_142ffa4f0 reads the entity's item component (shared with _GET_ENTITY_ITEM_USE_COUNT etc.) id, default 0x039094F0 without one; shared.cs uses it as a has-item test."
}
```
