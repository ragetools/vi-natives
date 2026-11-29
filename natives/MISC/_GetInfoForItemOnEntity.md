---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_INFO_FOR_ITEM_ON_ENTITY

```c
// 0x55B7A478431ADA8F
void _GET_INFO_FOR_ITEM_ON_ENTITY(Entity p0, Any* p1, Any* p2);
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
 "estimate": "MISC::_GET_INFO_FOR_ITEM_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, &int, &struct) void: entity 1407ba630, component 1450da490: copies +0x1030 (int) and +0x1038/+0x1040 (default DAT_14abb6900/08) out; used with _ITEMDATABASE_IS_KEY_VALID and carriable entity lists; model estimate kept (fits GET_INDEXED_ITEM_IN_ITEMSET..GET_INTERIOR_AT_COORDS_WITH_TYPE)"
}
```
