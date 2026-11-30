---
ns: MISC
aliases: ["_IS_CONTENT_ITEM_VISIBLE"]
confidence: rage.tools estimate low
---
## _IS_CONTENT_COLLECTION_CONTAINING_ITEM

```c
// 0x0D225FE03F489D7F
BOOL _IS_CONTENT_COLLECTION_CONTAINING_ITEM(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD3F20",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_IS_CONTENT_COLLECTION_CONTAINING_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142b33580: lookup in sibling map DAT_1492dff80 by hash, then the 2-cell System.Guid scripts build; used per element after 0x4212(set) and near UNLOCK_IS_UNLOCKED in hub scripts; verb guessed"
}
```
