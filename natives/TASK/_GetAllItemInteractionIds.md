---
ns: TASK
aliases: ["GET_AVAILABLE_INTERACTION_COUNT"]
confidence: rage.tools estimate low
---
## _GET_ALL_ITEM_INTERACTION_IDS

```c
// 0x5448A7292CE1DA13
Any _GET_ALL_ITEM_INTERACTION_IDS();
```

## Return value

## Research
```json
{
 "rva": "0x044BE4A0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "TASK::_GET_ALL_ITEM_INTERACTION_IDS",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1420f4640 allocates a script array and appends every live entry of a 0x48-byte pooled table (16 per 0x490 block); shared.cs copies result[i].f_0 ints. Pool identity is a guess from the neighbouring item-interaction natives."
}
```
