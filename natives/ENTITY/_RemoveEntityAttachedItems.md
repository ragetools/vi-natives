---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REMOVE_ENTITY_ATTACHED_ITEMS

```c
// 0x7D8E439A8AB6C83D
void _REMOVE_ENTITY_ATTACHED_ITEMS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10E30",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_REMOVE_ENTITY_ATTACHED_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 143c29c60: generic entity, 140f190c0(entity, 1, 1, 0, 0) walks the item table bitset (DAT_14ab83ed0/ed8/ef0) for the entity, then 1451f29f0 -> 140337170({entity, -1}); one call; meaning guessed"
}
```
