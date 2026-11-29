---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_ENTITY_FLAG_ITEM_56

```c
// 0x1CA2A6463CAA602A
void _SET_ENTITY_FLAG_ITEM_56(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16B40",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_ENTITY_FLAG_ITEM_56",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool) -> 1459ac1d0: world item of the entity (1459ac220, type 6), its component (140adfb80 by +0x9c) flag 0x38 = bool (141b6fbe0); callers: after IS_PICKUP_WEAPON_OBJECT_VALID, and with HIDE_PORTABLE_PICKUP_WHEN_DETACHED + FREEZE_ENTITY_POSITION; flag meaning unknown; must sort before SET_ENTITY_FLAG_SUPPRESS_SHADOW"
}
```
