---
ns: OBJECT
confidence: rage.tools estimate low
---
## _REQUEST_OBJECT_HIGH_DETAIL_MODEL

```c
// 0x37FAB8C8CE7F39E4
void _REQUEST_OBJECT_HIGH_DETAIL_MODEL(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C16430",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_REQUEST_OBJECT_HIGH_DETAIL_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object) -> resolves CObject (14133bbd0, class 0x9CEC50B6) and does nothing more; callers run it right before SET_ENTITY_LOD_DIST on props; sorts between REMOVE_PICKUP and ROTATE_OBJECT"
}
```
