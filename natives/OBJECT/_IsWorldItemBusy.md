---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_WORLD_ITEM_BUSY

```c
// 0x744F16C49CD74411
BOOL _IS_WORLD_ITEM_BUSY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0E90",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_WORLD_ITEM_BUSY",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f39f0: object entities only (type 4), state test FUN_14059ed10 on the item component; scripts check it after _IS_WORLD_ITEM_USED_BY_PED and with ITEMDATABASE tags before using an item"
}
```
