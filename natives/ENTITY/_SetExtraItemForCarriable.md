---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_EXTRA_ITEM_FOR_CARRIABLE

```c
// 0x6DDF1206165E7BFC
void _SET_EXTRA_ITEM_FOR_CARRIABLE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15150",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_EXTRA_ITEM_FOR_CARRIABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, &item struct): FUN_143c25640 -> carriable component 0x21 (FUN_1450da490), acts when any of its item slots +0x230/+0x248/+0x260/+0x278 is filled; called on the same objects as 11F7 (_SET_EXTRA_ITEM_FOR_PED, wave 3) with the same item struct and _ITEMDATABASE_DOES_ITEM_HAVE_TAG; sorts before 11F7"
}
```
