---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CACHE_ENTITY_HASH_LIST

```c
// 0x1DAF9AF03C1C9880
void _CACHE_ENTITY_HASH_LIST(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7F410",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_CACHE_ENTITY_HASH_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, list object): entity via 14133bbd0 with +0x38 non-null, then a large routine (144abc1c0) filling local records from the list; one call; before CAN_ANCHOR_BOAT_HERE"
}
```
