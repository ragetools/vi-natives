---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_ENTITY_ITEM_FLAG_20

```c
// 0x2C5AF4C43264E58B
void _SET_ENTITY_ITEM_FLAG_20(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C16C60",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_ENTITY_ITEM_FLAG_20",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool) -> world item component (same path as 0x1CA2) flag 0x14 = bool; the caller sets it on a freshly created object when the creation was not cancelled; sorts after SET_ENTITY_FLAG_SUPPRESS_SHADOW"
}
```
