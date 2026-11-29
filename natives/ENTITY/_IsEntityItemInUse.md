---
ns: ENTITY
confidence: rage.tools estimate low
---
## _IS_ENTITY_ITEM_IN_USE

```c
// 0x4E8B8FB65B80AA74
BOOL _IS_ENTITY_ITEM_IN_USE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C18120",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_IS_ENTITY_ITEM_IN_USE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: CEntity (140350170), component 144fa4e80(+0x9c) +0x258 != 0; one call: an item-tagged entity (_ITEMDATABASE_DOES_ITEM_HAVE_TAG) is skipped unless this is true; meaning of +0x258 not shown"
}
```
