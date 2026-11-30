---
ns: ENTITY
aliases: ["SET_DEBUG_CAM_ACTIVE"]
confidence: rage.tools estimate low
---
## _UNLINK_ENTITY_GROUP

```c
// 0xC8464BDF931E95A6
void _UNLINK_ENTITY_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9AA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ENTITY::_UNLINK_ENTITY_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "0x143cdb6e0 enumerates the entities registered under id, undoes per-entity state (0x143b28cd0/29140/987b60), then erases id from lists 0x1492e1de0, 0x1492e2808 and a hash set; shared.cs calls it in Method_5 (disable) with this.f_C"
}
```
