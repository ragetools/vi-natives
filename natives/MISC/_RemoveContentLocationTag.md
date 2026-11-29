---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_CONTENT_LOCATION_TAG

```c
// 0x35AA1A4E49E43CEA
BOOL _REMOVE_CONTENT_LOCATION_TAG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD5CF0",
 "calls": 30,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_REMOVE_CONTENT_LOCATION_TAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash, hash) -> FUN_142f695a0 on the DAT_149e25070 record: swap-removes the hash from the int list +0x2C/+0x30 and returns whether it was there; scripts pair it with 0x415DC3BF59158479 (the add); placeholder noun; sorts after RELEASE_PED_VISIBILITY_TRACKING"
}
```
