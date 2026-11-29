---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_AVAILABLE_LOCAL_PHOTO_HANDLE

```c
// 0xFB43FED3F2BB8213
void _GET_AVAILABLE_LOCAL_PHOTO_HANDLE(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C08C80",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_GET_AVAILABLE_LOCAL_PHOTO_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&out) -> 143c31860: 1428bf990(1) builds an id (0x400 | mode bits from 14ab56e38), 1428c0c00 creates the object (140aeb590, type 0x14abc4288) and writes it to *out (marks the script heap page); same id-pool helpers as E93A; the photo reading is unverified"
}
```
