---
ns: COLLECTABLE
aliases: ["_COLLECTABLE_GET_REWARD_ITEM"]
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_SAVE_ID

```c
// 0xB1C45259EB284998
Any _COLLECTABLE_GET_SAVE_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF340",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_SAVE_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "14208de80 resolves the collectable record and returns the 8-byte value its vfunc +0x18 writes; scripts read it first in item-description builders that then query GET_DATA_INT TintIndex and GET_DATA_BOOL."
}
```
