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
 "estimate_evidence": "143ce2cf0: when the launch-argument manager (14154c9a0) is active copies the two leading dwords of its record to *a, *b, else *a = -1; returns active. shared.cs guards with 0x4772AFEDF55520CC and rejects a == -1 or b == 0."
}
```
