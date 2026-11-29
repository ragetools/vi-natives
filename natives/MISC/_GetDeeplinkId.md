---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEEPLINK_ID

```c
// 0xDDB2E05D1FB0A9F4
BOOL _GET_DEEPLINK_ID(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD14C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DEEPLINK_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&a, &b) -> bool: copies the two leading dwords of the manager DAT_147bb4f18 record (a = -1 when none); guarded by 0x4772AFEDF55520CC; sorts after the typed argument getters"
}
```
