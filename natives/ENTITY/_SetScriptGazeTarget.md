---
ns: ENTITY
aliases: ["_SET_SCRIPT_ENTITY_ITEM_INFO"]
confidence: rage.tools estimate low
---
## _SET_SCRIPT_GAZE_TARGET

```c
// 0x8D895E22CC55EBB1
void _SET_SCRIPT_GAZE_TARGET(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15EC0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_SCRIPT_GAZE_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves a dynamic entity, adds a missing component (14052a0c0) and copies the script struct into it; shared fills the struct (entity ref, item at +0x30) beside ITEMDATABASE calls"
}
```
