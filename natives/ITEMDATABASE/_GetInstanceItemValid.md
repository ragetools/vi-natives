---
ns: ITEMDATABASE
aliases: ["GET_IMPOUND_SLOT_VALID"]
confidence: rage.tools estimate low
---
## _GET_INSTANCE_ITEM_VALID

```c
// 0xD9BCAEDBF52DD574
BOOL _GET_INSTANCE_ITEM_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83600",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_GET_INSTANCE_ITEM_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "Instance pool 14a922ec8, returns byte record +0x50, false when stale. gamemodes.story000 resets a menu entry when it is false."
}
```
