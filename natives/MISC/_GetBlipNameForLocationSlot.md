---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_BLIP_NAME_FOR_LOCATION_SLOT

```c
// 0xBCB25652C4E6398B
int _GET_BLIP_NAME_FOR_LOCATION_SLOT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD0B10",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_BLIP_NAME_FOR_LOCATION_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, slot) -> hash: thunk_FUN_142f6a780 = location record (FUN_142f04fe0) slot array +0x50 (0x40 stride, count +0x4C) field +0x38; result passed to 0x2383CE86E9D52467(0, value, new object[0]) (text formatting); what the hash names is a guess"
}
```
