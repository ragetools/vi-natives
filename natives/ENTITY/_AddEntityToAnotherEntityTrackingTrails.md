---
ns: ENTITY
aliases: ["_ADD_ENTITY_TO_ENTITY_IGNORE_LIST"]
confidence: rage.tools estimate low
---
## _ADD_ENTITY_TO_ANOTHER_ENTITY_TRACKING_TRAILS

```c
// 0xE949D65FD9A8E239
void _ADD_ENTITY_TO_ANOTHER_ENTITY_TRACKING_TRAILS(Entity p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C04700",
 "calls": 12,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "ENTITY::_ADD_ENTITY_TO_ANOTHER_ENTITY_TRACKING_TRAILS",
 "estimate_confidence": "low",
 "estimate_evidence": "Between _ADD_ENTITY_TAG and _ADD_ENTITY_TO_ENTITY_MASK_WITH_INTENSITY. Adds entity component 0x24 if missing (14052a0c0) then registers the other dynamic entity with an int (1440d4200). Scripts pass a stored entity and 0; list purpose guessed."
}
```
