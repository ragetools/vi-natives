---
ns: OBJECT
aliases: ["_IS_ENTITY_ITEM_IN_USE"]
confidence: rage.tools estimate low
---
## _DOES_ENTITY_ITEM_HAVE_USES_REMAINING

```c
// 0x4E8B8FB65B80AA74
BOOL _DOES_ENTITY_ITEM_HAVE_USES_REMAINING(Entity p0);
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
 "estimate": "OBJECT::_DOES_ENTITY_ITEM_HAVE_USES_REMAINING",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity component 144fa4e80(+0x9c) +0x258 != 0; one call skips an item-tagged entity (_GET_OBJECT_ITEM_HASH + _ITEMDATABASE_DOES_ITEM_HAVE_TAG) unless this is true; field meaning unconfirmed"
}
```
