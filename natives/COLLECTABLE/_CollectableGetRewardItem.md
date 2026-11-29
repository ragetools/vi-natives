---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_GET_REWARD_ITEM

```c
// 0xB1C45259EB284998
Any _COLLECTABLE_GET_REWARD_ITEM(int p0);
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
 "estimate": "COLLECTABLE::_COLLECTABLE_GET_REWARD_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash) -> 64-bit: FUN_14208de80 resolves the item (FUN_14154f340) and calls vfunc +0x18 into an 8-byte out; scripts add the 64-bit results (e.g. 0xD5451010F16A068B) to an item list after looping 0x7BF2's array; 64-bit ids look like item-database ids; the reward reading is a guess"
}
```
