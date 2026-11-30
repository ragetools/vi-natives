---
ns: ENTITY
aliases: ["_REMOVE_DYNAMIC_DECAL"]
confidence: rage.tools estimate low
---
## _REMOVE_DYNAMIC_TRACKING_TRAIL

```c
// 0x10487757FAA18802
void _REMOVE_DYNAMIC_TRACKING_TRAIL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10DE0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ENTITY::_REMOVE_DYNAMIC_TRACKING_TRAIL",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches the 0xa0-byte trail records at 0x1492aefa0 (store shared with _REMOVE_ENTITY_FROM_TRACKING_TRAILS) by id and clears +0x69 and the entity at +0x6c (0x1ffff); script clears ids next to stopping looped ptfx."
}
```
