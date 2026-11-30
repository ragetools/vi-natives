---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_INFO_FOR_ITEM_ON_ENTITY

```c
// 0x55B7A478431ADA8F
void _GET_INFO_FOR_ITEM_ON_ENTITY(Entity p0, Any* p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E85C80",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_GET_INFO_FOR_ITEM_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves entity (1407ba630), its component 1450da490, copies +0x1030 (int) and +0x1038/+0x1040 out; callers check _ITEMDATABASE_IS_KEY_VALID on the result. Noun guessed."
}
```
