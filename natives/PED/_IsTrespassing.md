---
ns: PED
confidence: rage.tools estimate low
---
## _IS_TRESPASSING

```c
// 0xC5A271146D698CDF
BOOL _IS_TRESPASSING(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD2410",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_IS_TRESPASSING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped, kind mask (literal 7) -> thunk_FUN_141523d70: same component slot 0x10 as 0x6B0928717A6B6325; for each kind in the mask (1, 2, 4) FUN_141523e40 scans 0x1b10-byte zone records (+0x1e0 count, +0x1e8) and returns true when any kind scores 0; zone meaning is a guess"
}
```
