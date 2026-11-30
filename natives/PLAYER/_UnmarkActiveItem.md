---
ns: PLAYER
aliases: ["UNREGISTER_PLAYER_CALLBACK"]
confidence: rage.tools estimate low
---
## _UNMARK_ACTIVE_ITEM

```c
// 0x5FA7F3EA1E9AB816
void _UNMARK_ACTIVE_ITEM(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450A540",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_UNMARK_ACTIVE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14450d340: removes the 8-byte handle from the open-addressed hash set 0x1478b2280 (count 0x1478b228c--); story script calls it when an item's ref count reaches 0 after removing it from a list."
}
```
