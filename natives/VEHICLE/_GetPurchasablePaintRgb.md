---
ns: VEHICLE
aliases: ["_GET_RGB_FROM_PAINT_ITEM"]
confidence: rage.tools estimate low
---
## _GET_PURCHASABLE_PAINT_RGB

```c
// 0xCC9674C536710C5C
BOOL _GET_PURCHASABLE_PAINT_RGB(int p0, Any* p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A858D0",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_PURCHASABLE_PAINT_RGB",
 "estimate_confidence": "low",
 "estimate_evidence": "item found in table DAT_14ab83eb8, its colour item looked up in DAT_14a922f70, packed colour resolved (140019da0) and bytes 0/8/16 written to three ints; shared.cs averages two items' colours; noun guessed"
}
```
